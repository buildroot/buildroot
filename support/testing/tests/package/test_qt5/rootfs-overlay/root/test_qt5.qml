import QtQuick 2.15
import QtQuick.Window 2.15

// Each check prints "PASS <name>" or "FAIL <name>". qmlscene exits
// with 1 when a check fails, with 0 when all of them pass.
Window {
    id: root
    width: 64
    height: 64
    visible: true

    property bool failed: false

    function check(name, ok) {
        console.log((ok ? "PASS " : "FAIL ") + name)
        if (!ok)
            failed = true
    }

    Rectangle {
        id: rect
        width: 32
        height: 16
        color: "red"
    }

    Timer {
        id: timer
        interval: 100
        onTriggered: {
            root.check("timer", true)
            Qt.exit(root.failed ? 1 : 0)
        }
    }

    Component.onCompleted: {
        check("js", [1, 2, 3].map(function(x) { return x * 2 }).join(",") === "2,4,6")
        check("json", JSON.parse('{"a": 42}').a === 42)
        check("quick", rect.width * rect.height === 512 && Qt.colorEqual(rect.color, "#ff0000"))
        timer.start()
    }
}
