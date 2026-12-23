// Joshémon for the Mac: one window around the cartridge player in player.c, with keyboard and controller.
import AppKit
import GameController
import SwiftUI

// Mac key codes, by place on the keyboard, the same keys mGBA uses
let keyboard: [UInt16: UInt32] = [
    7: Key.a, 6: Key.b, 51: Key.select, 36: Key.start, // X, Z, Delete, Return
    124: Key.right, 123: Key.left, 126: Key.up, 125: Key.down,
    1: Key.r, 0: Key.l, // S, A
]

final class AppDelegate: NSObject, NSApplicationDelegate {
    private var typed: UInt32 = 0 { didSet { player_keys(typed | pad) } }
    private var pad: UInt32 = 0 { didSet { player_keys(typed | pad) } }

    func applicationDidFinishLaunching(_ note: Notification) {
        NSEvent.addLocalMonitorForEvents(matching: [.keyDown, .keyUp]) { [weak self] event in
            guard let self = self, let key = keyboard[event.keyCode] else { return event }
            if event.type == .keyUp { self.typed &= ~key; return nil }
            if event.modifierFlags.contains(.command) { return event } // menu shortcuts
            self.typed |= key
            return nil
        }
        let center = NotificationCenter.default
        center.addObserver(self, selector: #selector(connected), name: .GCControllerDidConnect, object: nil)
        center.addObserver(self, selector: #selector(disconnected), name: .GCControllerDidDisconnect, object: nil)
        for controller in GCController.controllers() { listen(to: controller) }
    }

    @objc private func connected(_ note: Notification) {
        if let controller = note.object as? GCController { listen(to: controller) }
    }

    @objc private func disconnected(_ note: Notification) { pad = 0 }

    // Key-ups go to another app once this one is behind it, so let go of everything
    func applicationDidResignActive(_ note: Notification) { typed = 0; pad = 0 }

    func applicationShouldTerminateAfterLastWindowClosed(_ app: NSApplication) -> Bool { true }

    private func listen(to controller: GCController) {
        controller.extendedGamepad?.valueChangedHandler = { [weak self] g, _ in
            var m: UInt32 = 0
            if g.buttonA.isPressed { m |= Key.a }
            if g.buttonB.isPressed { m |= Key.b }
            if g.buttonOptions?.isPressed == true { m |= Key.select }
            if g.buttonMenu.isPressed { m |= Key.start }
            if g.dpad.right.isPressed || g.leftThumbstick.right.isPressed { m |= Key.right }
            if g.dpad.left.isPressed || g.leftThumbstick.left.isPressed { m |= Key.left }
            if g.dpad.up.isPressed || g.leftThumbstick.up.isPressed { m |= Key.up }
            if g.dpad.down.isPressed || g.leftThumbstick.down.isPressed { m |= Key.down }
            if g.rightShoulder.isPressed { m |= Key.r }
            if g.leftShoulder.isPressed { m |= Key.l }
            self?.pad = m
        }
    }
}

@main
struct JoshemonApp: App {
    @NSApplicationDelegateAdaptor(AppDelegate.self) private var delegate

    var body: some Scene {
        WindowGroup("Joshémon") {
            Screen()
                .frame(minWidth: 480, idealWidth: 720, maxWidth: .infinity, minHeight: 320, idealHeight: 480, maxHeight: .infinity)
                .background(Color.black)
        }
        .commands { CommandGroup(replacing: .newItem) {} } // one cartridge, one window
    }
}
