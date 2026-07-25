// static/js/ton.js

const tonConnectUI = new TON_CONNECT_UI.TonConnectUI({
    manifestUrl: `${window.location.origin}/tonconnect-manifest.json`
});

window.tonConnectUI = tonConnectUI;

let walletConnected = false;

// Следим за состоянием кошелька
tonConnectUI.onStatusChange(wallet => {

    const addressElement = document.getElementById("address");
    const connectBtn = document.getElementById("connectBtn");

    if (!wallet) {

        walletConnected = false;

        addressElement.textContent = "Not Connected";
        connectBtn.textContent = "Connect Wallet";

        return;
    }

    walletConnected = true;

    const address = wallet.account.address;

    addressElement.textContent =
        address.slice(0, 6) +
        "..." +
        address.slice(-6);

    connectBtn.textContent = "✅ Connected";

});

// Ждем загрузки страницы
document.addEventListener("DOMContentLoaded", () => {

    const connectBtn = document.getElementById("connectBtn");

    connectBtn.addEventListener("click", async () => {

        try {

            if (walletConnected) {

                await tonConnectUI.disconnect();
                return;

            }

            await tonConnectUI.openModal();

        } catch (e) {

            alert("Ошибка: " + e.message);

        }

    });

});