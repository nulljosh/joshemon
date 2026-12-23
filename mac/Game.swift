// What the Mac and iPhone apps share: the GBA keys, starting the game, and its picture.
import SwiftUI

// GBA key bits, in the hardware's order
enum Key {
    static let a: UInt32 = 1, b: UInt32 = 2, select: UInt32 = 4, start: UInt32 = 8
    static let right: UInt32 = 16, left: UInt32 = 32, up: UInt32 = 64, down: UInt32 = 128
    static let r: UInt32 = 256, l: UInt32 = 512
}

// Runs once, on first use. The save goes in Application Support, which is inside the container on iPhone and when the Mac app is sandboxed.
let playing: Bool = {
    let files = FileManager.default
    guard let rom = Bundle.main.path(forResource: "joshemon", ofType: "gba"),
          let support = try? files.url(for: .applicationSupportDirectory, in: .userDomainMask, appropriateFor: nil, create: true)
    else { return false }
    let folder = support.appendingPathComponent("Joshemon")
    try? files.createDirectory(at: folder, withIntermediateDirectories: true)
    return player_start(rom, folder.appendingPathComponent("joshemon.sav").path) != 0
}()

struct Screen: View {
    var body: some View {
        if playing {
            TimelineView(.animation) { time in picture(at: time.date) }
        } else {
            Text("The game could not start.").foregroundColor(.white)
        }
    }

    private func picture(at _: Date) -> some View {
        let width = Int(SCREEN_W), height = Int(SCREEN_H)
        var pixels = [UInt8](repeating: 0, count: width * height * 4)
        player_frame(&pixels)
        let image = CGImage(
            width: width, height: height, bitsPerComponent: 8, bitsPerPixel: 32, bytesPerRow: width * 4,
            space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGBitmapInfo(rawValue: CGImageAlphaInfo.noneSkipLast.rawValue),
            provider: CGDataProvider(data: Data(pixels) as CFData)!, decode: nil, shouldInterpolate: false, intent: .defaultIntent)!
        return Image(decorative: image, scale: 1).interpolation(.none).resizable().aspectRatio(contentMode: .fit)
    }
}
