document.addEventListener("submit", async function (event) {
    const form = event.target;

    if (!form.classList.contains("star-form")) {
        return;
    }

    event.preventDefault();

    const button = form.querySelector(".star-button");
    const formData = new FormData(form);

    button.disabled = true;

    try {
        const response = await fetch(form.action, {
            method: "POST",
            body: formData
        });

        if (response.redirected) {
            window.location.href =
                "/accounts/login/?next=" +
                encodeURIComponent(window.location.pathname);
            return;
        }

        if (!response.ok) {
            throw new Error("찜하기 요청 실패");
        }

        const data = await response.json();

        if (data.starred) {
            button.textContent = "★";
        } else {
            button.textContent = "☆";
        }
    } catch (error) {
        console.error(error);
        alert("찜하기 처리 중 오류가 발생했습니다.");
    } finally {
        button.disabled = false;
    }
});

document.addEventListener("submit", async function (event) {
    const form = event.target;

    if (!form.classList.contains("interest-form")) {
        return;
    }

    event.preventDefault();

    const button = event.submitter;
    const buttons = form.querySelectorAll("button");
    const interestValue = form.querySelector(".interest-value");

    const formData = new FormData(form);
    formData.set("direction", button.value);

    buttons.forEach(function (btn) {
        btn.disabled = true;
    });

    try {
        const response = await fetch(form.action, {
            method: "POST",
            body: formData
        });

        if (response.redirected) {
            window.location.href =
                "/accounts/login/?next=" +
                encodeURIComponent(
                    window.location.pathname + window.location.search
                );
            return;
        }

        if (!response.ok) {
            throw new Error("관심도 변경 요청 실패");
        }

        const data = await response.json();

        interestValue.textContent = data.interest;

    } catch (error) {
        console.error(error);
        alert("관심도 변경 중 오류가 발생했습니다.");
    } finally {
        buttons.forEach(function (btn) {
            btn.disabled = false;
        });
    }
});