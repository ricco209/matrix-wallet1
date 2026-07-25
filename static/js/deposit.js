// static/js/deposit.js

const DEPOSIT_ADDRESS =
    "UQB-HponAcoF55wBd1Gj__e2ZFRfmoyQUyp9qC7Xb7DMOS8l";

export function initDeposit() {

    const depositBtn = document.getElementById("depositBtn");
    const modal = document.getElementById("depositModal");

    const confirmBtn = document.getElementById("depositConfirm");
    const cancelBtn = document.getElementById("depositCancel");

    const amountInput = document.getElementById("depositAmount");

    if (!depositBtn) return;

    depositBtn.onclick = () => {

        modal.style.display = "flex";
        amountInput.value = "";

    };

    cancelBtn.onclick = () => {

        modal.style.display = "none";

    };

    confirmBtn.onclick = async () => {

        const amount = Number(amountInput.value);

        if (!amount || amount <= 0) {

            alert("Введите сумму TON.");

            return;

        }

        modal.style.display = "none";

        alert(
            "Следующий этап:\n\n" +
            amount +
            " TON\n\nбудет отправлено на\n\n" +
            DEPOSIT_ADDRESS
        );

    };

}