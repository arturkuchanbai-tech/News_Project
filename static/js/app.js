const API = "/api/v1/";

let token = localStorage.getItem("token");
let isRegister = false;


// ==========================================
// ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
// ==========================================

// Получение текущей даты в формате YYYY-MM-DD
function getToday() {
    const date = new Date();
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, "0");
    const day = String(date.getDate()).padStart(2, "0");

    return `${year}-${month}-${day}`;
}


// Получение списка из API
function getList(data) {
    if (Array.isArray(data)) {
        return data;
    }

    if (data && Array.isArray(data.results)) {
        return data.results;
    }

    return [];
}


// Безопасное отображение ошибки
function showError(error) {
    if (typeof error === "string") {
        return error;
    }

    if (error && typeof error === "object") {
        return Object.entries(error)
            .map(([key, value]) => `${key}: ${Array.isArray(value) ? value.join(", ") : value}`)
            .join("\n");
    }

    return "Произошла неизвестная ошибка";
}


// Универсальный запрос к API
async function apiRequest(endpoint, method = "GET", data = null) {

    const headers = {
        "Content-Type": "application/json"
    };

    if (token) {
        headers["Authorization"] = `Token ${token}`;
    }

    const options = {
        method,
        headers
    };

    if (data !== null) {
        options.body = JSON.stringify(data);
    }

    const response = await fetch(API + endpoint, options);

    const result = await response.json().catch(() => ({}));

    if (!response.ok) {
        throw new Error(
            showError(
                result.error ||
                result.detail ||
                result
            )
        );
    }

    return result;
}


// ==========================================
// ЭЛЕМЕНТЫ HTML
// ==========================================

const authSection = document.getElementById("auth-section");
const dashboard = document.getElementById("dashboard");
const authForm = document.getElementById("auth-form");

const usernameInput = document.getElementById("username");
const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");

const authMessage = document.getElementById("auth-message");


// ==========================================
// АВТОРИЗАЦИЯ
// ==========================================

document.getElementById("login-tab").addEventListener("click", () => {

    isRegister = false;

    emailInput.hidden = true;

    document.getElementById("login-tab").classList.add("active");
    document.getElementById("register-tab").classList.remove("active");

    authForm.querySelector("button").textContent = "Войти";
});


document.getElementById("register-tab").addEventListener("click", () => {

    isRegister = true;

    emailInput.hidden = false;

    document.getElementById("register-tab").classList.add("active");
    document.getElementById("login-tab").classList.remove("active");

    authForm.querySelector("button").textContent = "Зарегистрироваться";
});


authForm.addEventListener("submit", async (event) => {

    event.preventDefault();

    const username = usernameInput.value.trim();
    const password = passwordInput.value;

    try {

        let result;

        if (isRegister) {

            result = await apiRequest(
                "users/register/",
                "POST",
                {
                    username,
                    email: emailInput.value.trim(),
                    password
                }
            );

        } else {

            result = await apiRequest(
                "users/login/",
                "POST",
                {
                    username,
                    password
                }
            );

        }

        token = result.token;

        localStorage.setItem("token", token);

        authMessage.textContent = "";

        showDashboard();

    } catch (error) {

        authMessage.textContent = error.message;

    }

});


// ==========================================
// ЛИЧНЫЙ КАБИНЕТ
// ==========================================

function showDashboard() {

    authSection.hidden = true;
    dashboard.hidden = false;

    document.getElementById("today-date").textContent =
        new Date().toLocaleDateString("ru-RU");

    // Устанавливаем сегодняшнюю дату
    document.getElementById("event-date").value = getToday();
    document.getElementById("horoscope-date").value = getToday();

    // Загружаем данные
    loadProfile();
    loadHabits();
    loadEvents();
    loadNews();
}


// ==========================================
// ПРОФИЛЬ
// ==========================================

async function loadProfile() {

    try {

        const profile = await apiRequest("users/profile/");

        document.getElementById("birth-date").value =
            profile.birth_date || "";

        document.getElementById("interests").value =
            (profile.interests || []).join(", ");

        document.getElementById("profile-info").textContent =
            `Возраст: ${profile.age ?? "не указан"} | Знак зодиака: ${profile.zodiac_sign ?? "не указан"}`;

        document.getElementById("welcome-user").textContent =
            profile.username;

    } catch (error) {

        console.error("Ошибка загрузки профиля:", error);

    }

}


document.getElementById("profile-form").addEventListener("submit", async (event) => {

    event.preventDefault();

    try {

        const interests = document.getElementById("interests")
            .value
            .split(",")
            .map(item => item.trim())
            .filter(Boolean);

        await apiRequest(
            "users/profile/",
            "PATCH",
            {
                birth_date: document.getElementById("birth-date").value || null,
                interests
            }
        );

        await loadProfile();

        alert("Профиль сохранён!");

    } catch (error) {

        alert(error.message);

    }

});


// ==========================================
// ПРИВЫЧКИ
// ==========================================

async function loadHabits() {

    const container = document.getElementById("habits-list");

    container.textContent = "Загрузка привычек...";

    try {

        const data = await apiRequest("habits/");
        const habits = getList(data);

        container.innerHTML = "";

        if (habits.length === 0) {
            container.textContent = "Пока нет привычек. Добавь первую!";
            return;
        }

        habits.forEach(habit => {

            const item = document.createElement("div");

            const title = document.createElement("span");
            title.textContent = habit.title;

            const button = document.createElement("button");

            button.textContent = habit.is_completed
                ? "Выполнено ✓"
                : "Отметить выполнение";

            button.addEventListener("click", async () => {

                try {

                    await apiRequest(
                        `habits/${habit.id}/complete/`,
                        "POST"
                    );

                    await loadHabits();

                } catch (error) {

                    alert(error.message);

                }

            });

            item.append(title, button);
            container.appendChild(item);

        });

    } catch (error) {

        container.textContent = "Ошибка: " + error.message;

    }

}


// Добавление привычки
document.getElementById("add-habit").addEventListener("click", async () => {

    const input = document.getElementById("habit-title");
    const title = input.value.trim();

    if (!title) {
        alert("Введите название привычки!");
        return;
    }

    try {

        await apiRequest(
            "habits/",
            "POST",
            {
                title
            }
        );

        input.value = "";

        await loadHabits();

    } catch (error) {

        alert(error.message);

    }

});


// ==========================================
// КАЛЕНДАРЬ
// ==========================================

async function loadEvents() {

    const container = document.getElementById("events-list");

    container.textContent = "Загрузка событий...";

    try {

        const data = await apiRequest("calendar/events/");
        const events = getList(data);

        container.innerHTML = "";

        if (events.length === 0) {
            container.textContent = "Событий пока нет.";
            return;
        }

        events.forEach(event => {

            const item = document.createElement("div");

            const title = document.createElement("strong");
            title.textContent = event.title;

            const date = document.createElement("p");
            date.textContent = event.date;

            const description = document.createElement("p");
            description.textContent = event.description || "";

            item.append(title, date, description);

            container.appendChild(item);

        });

    } catch (error) {

        container.textContent = "Ошибка: " + error.message;

    }

}


// Добавление события
document.getElementById("add-event").addEventListener("click", async () => {

    const title = document.getElementById("event-title").value.trim();
    const date = document.getElementById("event-date").value;

    if (!title || !date) {
        alert("Заполните название и дату события!");
        return;
    }

    try {

        await apiRequest(
            "calendar/events/",
            "POST",
            {
                title,
                date
            }
        );

        document.getElementById("event-title").value = "";

        await loadEvents();

        alert("Событие добавлено!");

    } catch (error) {

        alert(error.message);

    }

});


// ==========================================
// НОВОСТИ
// ==========================================

async function loadNews() {

    const container = document.getElementById("news-list");

    container.textContent = "Загрузка новостей...";

    try {

        const data = await apiRequest("news/");
        const articles = getList(data);

        container.innerHTML = "";

        if (articles.length === 0) {
            container.textContent = "Новостей пока нет. Нажми «Обновить новости».";
            return;
        }

        articles.forEach(article => {

            const item = document.createElement("div");

            const title = document.createElement("h3");
            title.textContent = article.title;

            const description = document.createElement("p");
            description.textContent = article.description || "";

            const link = document.createElement("a");
            link.textContent = "Читать новость";
            link.href = article.url;
            link.target = "_blank";
            link.rel = "noopener noreferrer";

            const source = document.createElement("small");
            source.textContent = article.source || "";

            const likeButton = document.createElement("button");
            likeButton.textContent = "👍 Интересно";

            const dislikeButton = document.createElement("button");
            dislikeButton.textContent = "👎 Не интересно";

            likeButton.addEventListener("click", () => {
                sendNewsFeedback(article.id, 1);
            });

            dislikeButton.addEventListener("click", () => {
                sendNewsFeedback(article.id, -1);
            });

            item.append(
                title,
                description,
                source,
                document.createElement("br"),
                link,
                document.createElement("br"),
                likeButton,
                dislikeButton
            );

            container.appendChild(item);

        });

    } catch (error) {

        container.textContent = "Ошибка загрузки новостей: " + error.message;

    }

}


// Обратная связь по новости
async function sendNewsFeedback(articleId, rating) {

    try {

        await apiRequest(
            `news/${articleId}/feedback/`,
            "POST",
            {
                rating
            }
        );

        await loadNews();

    } catch (error) {

        alert(error.message);

    }

}


// Обновление новостей
document.getElementById("refresh-news").addEventListener("click", async () => {

    const container = document.getElementById("news-list");

    container.textContent = "Ищем свежие новости...";

    try {

        await apiRequest("news/refresh/", "POST");

        await loadNews();

    } catch (error) {

        container.textContent = "Ошибка обновления: " + error.message;

    }

});


// ==========================================
// ГОРОСКОП
// ==========================================

document.getElementById("get-horoscope").addEventListener("click", async () => {

    const container = document.getElementById("horoscope-result");

    const date = document.getElementById("horoscope-date").value;

    if (!date) {
        alert("Выбери дату!");
        return;
    }

    container.textContent = "Получаем гороскоп...";

    try {

        const data = await apiRequest(
            `entertainment/horoscope/?date=${date}`
        );

        container.textContent =
            data.horoscope ||
            data.result ||
            data.description ||
            JSON.stringify(data);

    } catch (error) {

        container.textContent = "Ошибка: " + error.message;

    }

});


// ==========================================
// ТАРО
// ==========================================

document.getElementById("get-tarot").addEventListener("click", async () => {

    const container = document.getElementById("tarot-result");

    container.textContent = "Вытягиваем карту...";

    try {

        const data = await apiRequest(
            "entertainment/tarot/",
            "POST",
            {}
        );

        container.innerHTML = "";

        const title = document.createElement("h3");
        title.textContent = data.result || "Карта Таро";

        const description = document.createElement("p");
        description.textContent = data.description || "";

        container.append(title, description);

    } catch (error) {

        container.textContent = "Ошибка: " + error.message;

    }

});


// ==========================================
// КУБИК
// ==========================================

document.getElementById("roll-dice").addEventListener("click", async () => {

    const container = document.getElementById("dice-result");

    container.textContent = "Бросаем кубик...";

    try {

        const data = await apiRequest(
            "entertainment/dice/",
            "POST",
            {}
        );

        container.textContent =
            `🎲 Выпало: ${data.result}. ${data.description || ""}`;

    } catch (error) {

        container.textContent = "Ошибка: " + error.message;

    }

});


// ==========================================
// ИСТОРИЯ ДЕЙСТВИЙ
// ==========================================

async function loadHistory() {

    const container = document.getElementById("history-list");

    container.textContent = "Загрузка истории...";

    try {

        const data = await apiRequest("entertainment/history/");
        const history = getList(data);

        container.innerHTML = "";

        if (history.length === 0) {
            container.textContent = "История пока пуста.";
            return;
        }

        history.forEach(item => {

            const element = document.createElement("div");

            const type = document.createElement("strong");

            type.textContent = item.result_type === "TAROT"
                ? "🃏 Таро"
                : "🎲 Кубик";

            const result = document.createElement("p");
            result.textContent = item.result;

            const description = document.createElement("p");
            description.textContent = item.description || "";

            const date = document.createElement("small");
            date.textContent = new Date(item.created_at).toLocaleString("ru-RU");

            element.append(type, result, description, date);

            container.appendChild(element);

        });

    } catch (error) {

        container.textContent = "Ошибка: " + error.message;

    }

}


document.getElementById("load-history").addEventListener("click", loadHistory);


// ==========================================
// ВЫХОД
// ==========================================

document.getElementById("logout-button").addEventListener("click", () => {

    localStorage.removeItem("token");

    token = null;

    dashboard.hidden = true;
    authSection.hidden = false;

});


// ==========================================
// ПРОВЕРКА АВТОРИЗАЦИИ
// ==========================================

async function init() {

    if (token) {

        try {

            await apiRequest("users/profile/");

            showDashboard();

        } catch (error) {

            localStorage.removeItem("token");

            token = null;

        }

    }

}


init();