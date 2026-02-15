async function getHello() {
    const res = await fetch("/api/hello");
    const data = await res.json();
    document.getElementById("output").innerText = data.message;
}

async function addNumbers() {
    const res = await fetch("/api/add/5/7");
    const data = await res.json();
    document.getElementById("output").innerText = "Result: " + data.result;
}
