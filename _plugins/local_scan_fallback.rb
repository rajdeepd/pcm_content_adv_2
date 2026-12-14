# frozen_string_literal: true

# Serves phase-book and exercise-book page images from the local Dropbox
# folder when the browser asks for /local-scans/<key>/page-NNN.png.
# Used as the fallback (and, on localhost, the first source) while S3 is down.
# `jekyll build` never mounts this; the hook only wraps `jekyll serve`.
# Images are read in place. Nothing is copied into the site.

require "jekyll/commands/serve"
require "webrick"

module PcmLocalScanFallback
  MODULUS = File.expand_path("~/Dropbox/Dropbox/modulus 2026").freeze

  # Keys match pcm_local_scan_fallback.html.
  # Each value is [phase folder, book folder] under MODULUS.
  BOOKS = {
    "chem-ph2-book" => ["phase2", "chem phase2 book"],
    "chem-ph3-book" => ["phase3", "chem phase 3 book"],
    "phy-ph3-book" => ["phase3", "physics phase 3 phasebook"],
    "phy-ph3-book-2" => ["phase3", "phase 3 physics phase book complete/cleaned"],
    "phy-ph3-ex" => ["phase3", "phase 3 physics exercise book"],
    "math-ph3-book" => ["phase3", "maths-phase3-book"],
    "math-ph3-ex" => ["phase3", "maths phase 3 exercise book"],
    "chem-ph34-ex" => ["phase3", "chem phase 3 and 4 exercise book"],
    "math-ph4-book" => ["phase4", "maths-phase4-book"],
  }.freeze

  class Servlet < WEBrick::HTTPServlet::AbstractServlet
    def do_GET(req, res)
      send_page(req, res)
    end

    def do_HEAD(req, res)
      send_page(req, res, body: false)
    end

    def send_page(req, res, body: true)
      info = req.path_info.to_s
      key, file = info.sub(%r{\A/}, "").split("/", 2)
      parts = BOOKS[key]
      raise WEBrick::HTTPStatus::NotFound unless parts && file =~ /\Apage-(\d{3})\.png\z/

      path = File.join(MODULUS, *parts, file)
      unless File.file?(path)
        alt = File.join(MODULUS, *parts, "__Page_#{Regexp.last_match(1)}.png")
        path = alt if File.file?(alt)
      end
      raise WEBrick::HTTPStatus::NotFound unless File.file?(path)

      res.status = 200
      res["Content-Type"] = "image/png"
      res["Cache-Control"] = "public, max-age=86400"
      data = File.binread(path)
      res["Content-Length"] = data.bytesize.to_s
      res.body = body ? data : ""
    end
  end
end

module Jekyll
  module Commands
    class Serve
      class << self
        unless method_defined?(:pcm_start_up_webrick_original)
          alias_method :pcm_start_up_webrick_original, :start_up_webrick

          def start_up_webrick(opts, destination)
            @reload_reactor.start(opts) if opts["livereload"]

            @server = WEBrick::HTTPServer.new(webrick_opts(opts)).tap { |o| o.unmount("") }
            @server.mount(opts["baseurl"].to_s, Servlet, destination, file_handler_opts)
            base = opts["baseurl"].to_s
            @server.mount("#{base}/local-scans", PcmLocalScanFallback::Servlet)
            Jekyll.logger.info "Local scans:", "#{base}/local-scans → #{PcmLocalScanFallback::MODULUS}"

            Jekyll.logger.info "Server address:", server_address(@server, opts)
            launch_browser @server, opts if opts["open_url"]
            boot_or_detach @server, opts
          end
        end
      end
    end
  end
end
