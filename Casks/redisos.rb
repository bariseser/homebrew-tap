cask "redisos" do
  version "0.0.2"
  sha256 "4566f89247689746ee6e1e3e791708b79674c1c34f70a14cb29510ee31d10417"

  url "https://github.com/bariseser/redisos/releases/download/v#{version}/redisos.dmg"
  name "redisos"
  desc "Native Redis client for macOS"
  homepage "https://github.com/bariseser/redisos"

  depends_on macos: ">= :sonoma"

  app "redisos.app"
end
