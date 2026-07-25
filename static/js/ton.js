// static/js/ton.js

const tonConnectUI = new TON_CONNECT_UI.TonConnectUI({
    manifestUrl: `${window.location.origin}/tonconnect-manifest.json`
});

window.tonConnectUI = tonConnectUI;

document.addEventListener("DOMContentLoaded", () => {
    const connectBtn = document.getElementById("connectBtn");

    connectBtn.addEventListener("click", async () => {
        alert("Кнопка нажата");

        try {
            alert("Открываем TON Connect");

            await tonConnectUI.openModal();

            alert("Модальное окно закрыто");
        } catch (e) {
            alert("Ошибка: " + e.message);
        }
    });
});