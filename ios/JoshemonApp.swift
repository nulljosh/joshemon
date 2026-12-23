// Joshémon for iPhone: the game on top and a touch pad under it. The player and the picture are shared with the Mac app, in ../mac.
import AVFoundation
import SwiftUI

// Every control sets its own keys here, so two thumbs can hold two controls at once
final class TouchPad {
    static let shared = TouchPad()
    private var held: [String: UInt32] = [:]

    func set(_ control: String, _ keys: UInt32) {
        held[control] = keys
        player_keys(held.values.reduce(0, |))
    }
}

struct Control<Face: View>: View {
    let name: String
    let keys: (CGPoint) -> UInt32
    let face: (UInt32) -> Face
    @GestureState private var down: UInt32 = 0 // goes back to 0 by itself, also when the system takes the touch away

    init(name: String, keys: @escaping (CGPoint) -> UInt32, @ViewBuilder face: @escaping (UInt32) -> Face) {
        self.name = name
        self.keys = keys
        self.face = face
    }

    var body: some View {
        face(down)
            .contentShape(Rectangle())
            .gesture(DragGesture(minimumDistance: 0).updating($down) { touch, state, _ in state = keys(touch.location) })
            .onChange(of: down) { keys in TouchPad.shared.set(name, keys) }
            .accessibilityElement()
            .accessibilityLabel(name)
    }
}

let ink = Color(red: 0.23, green: 0.26, blue: 0.31)
let grey = Color(red: 0.89, green: 0.91, blue: 0.94)
let pressed = Color(red: 0.74, green: 0.78, blue: 0.84)

struct PadButton: View {
    let name: String
    let key: UInt32
    let width: CGFloat
    let height: CGFloat

    var body: some View {
        Control(name: name, keys: { _ in key }) { down in
            Text(name)
                .font(.system(size: height * 0.4, weight: .semibold))
                .foregroundColor(ink)
                .frame(width: width, height: height)
                .background(Capsule().fill(down == 0 ? grey : pressed))
        }
    }
}

struct DirectionPad: View {
    private let size: CGFloat = 156

    var body: some View {
        Control(name: "Direction pad", keys: direction) { down in
            ZStack {
                RoundedRectangle(cornerRadius: 10).fill(grey).frame(width: size, height: size / 3)
                RoundedRectangle(cornerRadius: 10).fill(grey).frame(width: size / 3, height: size)
                arrow("chevron.up", down == Key.up).offset(y: -size / 3)
                arrow("chevron.down", down == Key.down).offset(y: size / 3)
                arrow("chevron.left", down == Key.left).offset(x: -size / 3)
                arrow("chevron.right", down == Key.right).offset(x: size / 3)
            }
            .frame(width: size, height: size)
        }
    }

    private func arrow(_ symbol: String, _ on: Bool) -> some View {
        Image(systemName: symbol)
            .font(.system(size: 20, weight: .semibold))
            .foregroundColor(ink)
            .frame(width: size / 3, height: size / 3)
            .background(RoundedRectangle(cornerRadius: 10).fill(on ? pressed : grey))
    }

    // One way at a time, like the game's walking. The thumb can slide from one arrow to the next.
    private func direction(_ touch: CGPoint) -> UInt32 {
        let x = touch.x - size / 2, y = touch.y - size / 2
        if max(abs(x), abs(y)) < 12 { return 0 }
        if abs(x) > abs(y) { return x > 0 ? Key.right : Key.left }
        return y > 0 ? Key.down : Key.up
    }
}

struct Handheld: View {
    var body: some View {
        VStack(spacing: 0) {
            ZStack {
                Color.black
                Screen()
            }
            .aspectRatio(CGFloat(SCREEN_W) / CGFloat(SCREEN_H), contentMode: .fit)
            HStack {
                PadButton(name: "L", key: Key.l, width: 88, height: 44)
                Spacer()
                PadButton(name: "R", key: Key.r, width: 88, height: 44)
            }
            .padding(16)
            Spacer(minLength: 0)
            HStack {
                DirectionPad()
                Spacer(minLength: 0)
                PadButton(name: "B", key: Key.b, width: 68, height: 68).offset(y: 24)
                PadButton(name: "A", key: Key.a, width: 68, height: 68).offset(y: -24)
            }
            .padding(.horizontal, 12)
            Spacer(minLength: 0)
            HStack(spacing: 24) {
                PadButton(name: "SELECT", key: Key.select, width: 100, height: 44)
                PadButton(name: "START", key: Key.start, width: 100, height: 44)
            }
            .padding(16)
        }
        .background(Color.white.ignoresSafeArea())
        .preferredColorScheme(.light)
    }
}

@main
struct JoshemonApp: App {
    @Environment(\.scenePhase) private var phase

    init() { try? AVAudioSession.sharedInstance().setCategory(.playback) }

    var body: some Scene {
        WindowGroup {
            Handheld()
                .onReceive(NotificationCenter.default.publisher(for: AVAudioSession.interruptionNotification)) { note in
                    let type = note.userInfo?[AVAudioSessionInterruptionTypeKey] as? UInt
                    if type == AVAudioSession.InterruptionType.ended.rawValue { resume() }
                }
        }
        .onChange(of: phase) { now in
            if now == .active { resume() } else { player_run(0) }
        }
    }

    // The sound sets the game's pace, so after a call or a trip to the home screen both have to start again
    private func resume() {
        try? AVAudioSession.sharedInstance().setActive(true)
        player_run(1)
    }
}
