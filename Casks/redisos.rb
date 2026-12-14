cask "redisos" do
  version "0.0.1"
  sha256 "42314d5c09b147bcd16ba424d193546dc967a9f0ac7dc5bdca16e1ddedf36785"

  url "https://github.com/bariseser/redisos/releases/download/v#{version}/redisos.dmg"
  name "redisos"
  desc "Native Redis client for macOS"
  homepage "https://github.com/bariseser/redisos"

  depends_on macos: ">= :sonoma"

  app "redisos.app"
end
