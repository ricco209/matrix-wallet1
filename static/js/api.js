// Базовый адрес API
const API = "";

// Универсальный запрос
async function request(url, options = {}) {
    try {
        const response = await fetch(API + url, {
            headers: {
                "Content-Type": "application/json"
            },
            ...options
        });

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        return await response.json();

    } catch (error) {
        console.error("API Error:", error);
        return null;
    }
}


// ===========================
// Проверка сервера
// ===========================

export async function getStatus() {
    return await request("/api/status");
}


// ===========================
// Сохранить кошелек
// ===========================

export async function saveWallet(data) {

    return await request("/api/wallet", {

        method: "POST",

        body: JSON.stringify(data)

    });

}


// ===========================
// Получить профиль
// ===========================

export async function getProfile(id) {

    return await request(`/api/profile/${id}`);

}


// ===========================
// Получить баланс
// ===========================

export async function getBalance(address) {

    return await request(`/api/balance/${address}`);

}


// ===========================
// Получить историю
// ===========================

export async function getHistory(address) {

    return await request(`/api/history/${address}`);

}