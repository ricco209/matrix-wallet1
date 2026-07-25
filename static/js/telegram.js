// Инициализация Telegram Mini App
const tg = window.Telegram.WebApp;

tg.ready();
tg.expand();

// Цвета Telegram
document.body.style.background = tg.themeParams.bg_color || "#0f172a";

// Информация о пользователе
export const telegramUser = tg.initDataUnsafe?.user || null;

// Функция получения данных пользователя
export function getTelegramUser() {
    if (!telegramUser) return null;

    return {
        id: telegramUser.id,
        first_name: telegramUser.first_name,
        last_name: telegramUser.last_name || "",
        username: telegramUser.username || "",
        language: telegramUser.language_code || "en"
    };
}

// Закрыть Mini App
export function closeApp() {
    tg.close();
}

// Показать уведомление
export function showAlert(text) {
    tg.showAlert(text);
}

// Показать popup
export function showPopup(title, message) {
    tg.showPopup({
        title: title,
        message: message,
        buttons: [
            {
                id: "ok",
                type: "ok"
            }
        ]
    });
}

console.log("Telegram Mini App initialized");
console.log(getTelegramUser());