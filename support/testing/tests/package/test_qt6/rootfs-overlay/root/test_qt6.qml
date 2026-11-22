import QtQuick
import QtQuick.Timeline
import QtQml.XmlListModel
import QtPositioning
import QtScxml
import QtWebSockets

// Each check prints "PASS <name>" or "FAIL <name>". The qml tool exits
// with 1 when a check fails, with 0 when all of them pass.
Window {
    id: root
    width: 64
    height: 64
    visible: true

    // The asynchronous checks still running
    property var pending: ["xmllistmodel", "canvas", "svg", "websockets", "scxml"]
    property bool failed: false

    function check(name, ok) {
        console.log((ok ? "PASS " : "FAIL ") + name)
        if (!ok)
            failed = true
    }

    // End an asynchronous check: only its first result counts
    function finish(name, ok) {
        var i = pending.indexOf(name)
        if (i < 0)
            return
        pending.splice(i, 1)
        check(name, ok)
        if (pending.length === 0)
            Qt.exit(failed ? 1 : 0)
    }

    Component.onCompleted: {
        // The JavaScript engine of QtQml
        check("js", JSON.stringify({ a: [1, 2] }) === '{"a":[1,2]}')

        // An object created by QtQuick
        var rect = Qt.createQmlObject("import QtQuick; Rectangle { width: 10 }", root)
        check("quick", rect.width === 10)

        // QtPositioning: one degree of longitude on the equator
        var distance = QtPositioning.coordinate(0, 0).distanceTo(QtPositioning.coordinate(0, 1))
        check("positioning", Math.abs(distance - 111195) < 200)

        // QtQuick.Timeline: the value half way between two keyframes
        timeline.currentFrame = 50
        check("timeline", Math.abs(animated.value - 5) < 0.001)
    }

    // XML parsing, done by QXmlStreamReader of qtbase
    XmlListModel {
        source: Qt.resolvedUrl("test_qt6.xml")
        query: "/items/item"
        XmlListModelRole { name: "name"; elementName: "name" }
        onStatusChanged: {
            if (status === XmlListModel.Ready || status === XmlListModel.Error) {
                root.finish("xmllistmodel", status === XmlListModel.Ready && count === 2)
            }
        }
    }

    // A triangle drawn from an SVG path string with Context2D.path
    Canvas {
        anchors.fill: parent
        onPaint: {
            var ctx = getContext("2d")
            ctx.fillStyle = "#ff0000"
            ctx.path = "M 0 0 L 32 32 L 0 32 Z"
            ctx.fill()
            var inside = ctx.getImageData(5, 20, 1, 1).data
            var outside = ctx.getImageData(20, 5, 1, 1).data
            root.finish("canvas", inside[0] === 255 && inside[3] === 255 && outside[3] === 0)
        }
    }

    // An SVG image, loaded by the image plugin of qtsvg
    Image {
        source: Qt.resolvedUrl("test_qt6.svg")
        onStatusChanged: {
            if (status === Image.Ready || status === Image.Error) {
                root.finish("svg", status === Image.Ready && implicitWidth === 32 && implicitHeight === 16)
            }
        }
    }

    // A WebSocket echo over the loopback interface
    WebSocketServer {
        id: server
        host: "127.0.0.1"
        listen: true
        onClientConnected: function(socket) {
            socket.onTextMessageReceived.connect(function(message) {
                socket.sendTextMessage(message)
            })
        }
    }

    WebSocket {
        id: client
        url: server.url
        active: server.url != ""
        onStatusChanged: function() {
            if (client.status === WebSocket.Open)
                client.sendTextMessage("ping")
            else if (client.status === WebSocket.Error)
                root.finish("websockets", false)
        }
        onTextMessageReceived: function(message) {
            root.finish("websockets", message === "ping")
        }
    }

    // An SCXML state machine: start in "off", go to "on" on "toggle"
    property int scxmlStep: 0

    function scxmlStable() {
        var machine = scxml.stateMachine
        scxmlStep += 1
        if (scxmlStep === 1 && machine.isActive("off"))
            machine.submitEvent("toggle")
        else
            finish("scxml", scxmlStep === 2 && machine.isActive("on"))
    }

    StateMachineLoader {
        id: scxml
        source: Qt.resolvedUrl("test_qt6.scxml")
        onStateMachineChanged: {
            if (stateMachine) {
                stateMachine.reachedStableState.connect(root.scxmlStable)
                stateMachine.start()
            }
        }
    }

    Item {
        id: animated
        property real value: 0
    }

    Timeline {
        id: timeline
        startFrame: 0
        endFrame: 100
        enabled: true
        KeyframeGroup {
            target: animated
            property: "value"
            Keyframe { frame: 0; value: 0 }
            Keyframe { frame: 100; value: 10 }
        }
    }

    Timer {
        interval: 90000
        running: true
        onTriggered: {
            root.check("timeout", false)
            Qt.exit(1)
        }
    }
}
