<!DOCTYPE html>
<html>
<head>
<title>Interview</title>

<style>
body {
    font-family: Arial;
    background: #f4f6f9;
    margin: 0;
}

.container {
    display: flex;
}

/* LEFT PANEL */
.left {
    width: 30%;
    background: #222;
    color: white;
    padding: 20px;
    text-align: center;
}

/* RIGHT PANEL */
.right {
    width: 70%;
    padding: 20px;
}

video {
    width: 100%;
    border-radius: 10px;
}

/* QUESTION BOX */
.question-box {
    background: white;
    padding: 20px;
    margin-bottom: 15px;
    border-radius: 10px;
}

/* ANSWER BOX */
textarea {
    width: 100%;
    height: 90px;
    font-size: 16px;
}

/* BUTTON */
button {
    padding: 10px 20px;
    background: #007bff;
    color: white;
    border: none;
    border-radius: 5px;
    cursor: pointer;
}

button:hover {
    background: #0056b3;
}
</style>

</head>

<body>

<div class="container">

<!-- LEFT -->
<div class="left">
<h2>Monitoring</h2>

<video id="video" autoplay muted></video>

<p id="faceStatus">Checking...</p>

<h3>Time Left</h3>
<p id="timer">20:00</p>
</div>

<!-- RIGHT -->
<div class="right">

<form id="form" action="/submit" method="POST">

{% for q in questions %}
<div class="question-box">

<p><b>Q{{loop.index}}: {{q}}</b></p>

<textarea name="answer{{loop.index0}}" id="ans{{loop.index0}}"></textarea>

<br><br>

<button type="button" onclick="startVoice({{loop.index0}})">
🎤 Speak Answer
</button>

</div>
{% endfor %}

<button type="submit">Submit Interview</button>

</form>

</div>

</div>

<!-- FACE API -->
<script src="https://cdn.jsdelivr.net/npm/face-api.js"></script>

<script>

// ================= CAMERA =================
const video = document.getElementById('video');

navigator.mediaDevices.getUserMedia({ video: true })
.then(stream => video.srcObject = stream)
.catch(() => alert("Please allow camera access"));


// ================= TIMER =================
let time = 20 * 60;

function startTimer() {
    setInterval(() => {

        let m = Math.floor(time / 60);
        let s = time % 60;

        document.getElementById("timer").innerText =
            m + ":" + (s < 10 ? "0" + s : s);

        if (time <= 0) {
            alert("⏰ Time Up!");
            document.getElementById("form").submit();
        }

        time--;

    }, 1000);
}


// ================= FACE DETECTION =================
let warningCount = 0;

async function startFaceDetection() {

    await faceapi.nets.tinyFaceDetector.loadFromUri('/static/models');
    await faceapi.nets.faceLandmark68Net.loadFromUri('/static/models');

    async function detect() {

        const detections = await faceapi
        .detectAllFaces(
            video,
            new faceapi.TinyFaceDetectorOptions({
                inputSize: 320,   // faster & smoother
                scoreThreshold: 0.5
            })
        )
        .withFaceLandmarks();

        console.log("Faces:", detections.length);

        // ❌ MULTIPLE PEOPLE
        if (detections.length >= 2) {
            alert("🚫 Multiple people detected! Interview aborted.");
            window.location.href = "/upload_page";
            return;
        }

        // ❌ NO FACE
        else if (detections.length === 0) {
            warningCount++;
            document.getElementById("faceStatus").innerText = "⚠ No Face";

            if (warningCount >= 5) {
                alert("🚫 No face detected repeatedly!");
                window.location.href = "/upload_page";
                return;
            }
        }

        // ✅ ONE FACE
        else {
            const landmarks = detections[0].landmarks;

            const nose = landmarks.getNose()[3].x;
            const leftEye = landmarks.getLeftEye()[0].x;
            const rightEye = landmarks.getRightEye()[3].x;

            const center = (leftEye + rightEye) / 2;

            if (Math.abs(nose - center) > 25) {
                warningCount++;
                document.getElementById("faceStatus").innerText = "⚠ Looking Away";
            } else {
                document.getElementById("faceStatus").innerText = "✔ Proper Position";
            }
        }

        // 🔥 NON-BLOCKING LOOP (IMPORTANT FIX)
        setTimeout(detect, 700);
    }

    detect();
}


// ================= VOICE =================
function startVoice(i) {

    let rec = new (window.SpeechRecognition || window.webkitSpeechRecognition)();

    rec.onresult = function(e) {
        document.getElementById("ans" + i).value =
            e.results[0][0].transcript;
    }

    rec.start();
}


// ================= START =================
startTimer();
startFaceDetection();

</script>

</body>
</html>