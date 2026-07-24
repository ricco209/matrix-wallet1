const tg = window.Telegram.WebApp;

tg.expand();

const btn = document.getElementById("connectBtn");

btn.onclick = async function () {

    const response = await fetch("/api/status");

    const data = await response.json();

    document.getElementById("address").innerHTML = data.network;

    document.getElementById("balance").innerHTML = data.version + " ETH";

    btn.innerHTML = data.status.toUpperCase();

}