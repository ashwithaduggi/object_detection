function startDetection() {
    fetch("/start", { method: "POST" })
        .then(res => res.json())
        .then(data => {
            document.getElementById("status").innerText = data.status;
        });
}
