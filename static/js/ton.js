// static/js/ton.js

const tonConnectUI = new TON_CONNECT_UI.TonConnectUI({
    manifestUrl: `${window.location.origin}/tonconnect-manifest.json`
});

window.tonConnectUI = tonConnectUI;

tonConnectUI.onStatusChange(wallet => {

    if (!wallet) {
        return;
    }

    alert(wallet.account.address);

});

document.addEventListener("DOMContentLoaded", () => {
    const connectBtn = document.getElementById("connectBtn");

    connectBtn.addEventListener("click", async () => {
        try {
            await tonConnectUI.openModal();
        } catch (e) {
            alert("Ошибка: " + e.message);
        }
    });
});