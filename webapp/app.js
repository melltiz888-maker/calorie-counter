const tg = window.Telegram.WebApp;
const user = tg.initDataUnsafe.user;

const API = "https://ТВОЙ-СЕРВЕР.onrender.com";

fetch(`${API}/user/${user.id}`)
.then(r => r.json())
.then(d => {
    document.getElementById("cal").innerText = d.calories;

    let h = document.getElementById("history");
    d.history.forEach(i => {
        let el = document.createElement("div");
        el.innerText = i.name + " " + i.calories;
        h.appendChild(el);
    });
});

document.getElementById("search").oninput = async (e) => {
    let res = await fetch(`${API}/search?q=${e.target.value}`);
    let data = await res.json();

    let div = document.getElementById("results");
    div.innerHTML = "";

    data.forEach(i => {
        let el = document.createElement("div");
        el.innerText = i.name + " " + i.calories;
        div.appendChild(el);
    });
};

function sendPhoto(){
    alert("Отправь фото в чат 📸");
}