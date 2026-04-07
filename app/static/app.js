async function load() {
    const response = await fetch('/api/notes');
    const data = await response.text();
    document.getElementById("text").value = data;
}

async function save() {
    const text = document.getElementById("text").value;
    const response = await fetch('/api/notes', {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({text})
    });
}

let timer;
document.getElementById("text").addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(save, 1500);
});

load();