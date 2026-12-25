let num1, num2, num3;
let randomNum = [];
let num = [];
let duplicated2;
let duplicated3;
let count;

const number1 = document.getElementById("number1");
const number2 = document.getElementById("number2");
const number3 = document.getElementById("number3");
const attempts = document.getElementById("attempts");
const results = document.getElementById("results");
const gameResultImg = document.getElementById("game-result-img");
const submitButton = document.querySelector(".submit-button");

function generateRandom(){ //랜덤한 값 생성 함수
    num1 = Math.floor((Math.random() * 10));
    while(duplicated2){
        let tmp = Math.floor((Math.random() * 10));
        if(num1 != tmp){
            num2 = tmp;
            duplicated2 = false;
        }
    }
    while(duplicated3){
        let tmp = Math.floor((Math.random() * 10));
        if(num1 != tmp && num2 != tmp){
            num3 = tmp;
            duplicated3 = false;
        }
    }
    randomNum.push(num1);
    randomNum.push(num2);
    randomNum.push(num3);
}

function initGame() {
    // 시도 가능 횟수 초기화
    count = 9;
    attempts.textContent = count;

    // 랜덤 숫자 초기화 및 생성
    randomNum.length = 0;
    duplicated2 = true;
    duplicated3 = true;
    generateRandom();

    // 입력창 초기화
    num.length = 0;
    number1.value = "";
    number2.value = "";
    number3.value = "";

    // 결과창 초기화
    results.innerHTML = "";
    gameResultImg.hidden = true;

    // 버튼 활성화
    submitButton.disabled = false;
}

//게임 초기화
initGame();

function renderResult(num, s, b, out) {
    // 새로운 결과 행 생성
    const row = document.createElement("div");
    row.className = "check-result";

    // 아웃인 경우
    if (out) {
        row.innerHTML = `
            <div class="left">
                ${num[0]} ${num[1]} ${num[2]}
            </div>
            <div>:</div>
            <div class="right">
                <span class="num-result out">O</span>
            </div>
        `;
    }

    // 스트라이크 또는 볼인 경우
    else {
        row.innerHTML = `
            <div class="left">
                ${num[0]} ${num[1]} ${num[2]}
            </div>
            <div>:</div>
            <div class="right">
                ${s} <span class="num-result strike">S</span>
                ${b} <span class="num-result ball">B</span>
            </div>
        `;
    }

    // 결과 목록에 추가
    results.appendChild(row);
}

function gameOver(checkResult) {
    gameResultImg.hidden = false;
    if (checkResult) {
        gameResultImg.src = "./success.png";
    } else {
        gameResultImg.src = "./fail.png";
    }

    // 확인하기 버튼 비활성화
    submitButton.disabled = true;
}

const check_numbers = function(){
    //input 유효성 검사
    if(number1.value === "" ||
        number2.value === "" ||
        number3.value === "" 
     ){
        number1.value = "";
        number2.value = "";
        number3.value = "";
        return;
    }
    let out = false;
    let b = 0;
    let s = 0;
    num.push(number1.value);
    num.push(number2.value);
    num.push(number3.value);
    
    //스크라이크, 볼, 아웃 판정
    for(let i = 0; i < 3; i++){
        for(let j = 0; j < 3; j++){
            if(randomNum[i] == num[j]){
                if(i == j) s++;
                else b++;
            }
        }
    }
    if(b == 0 && s == 0) out = true;
    
    //랜더링
    count--;
    attempts.textContent = count;
    renderResult(num, s, b, out);
    num.length = 0;
    number1.value = "";
    number2.value = "";
    number3.value = "";
    //승리 조건 검사
    if(s == 3){
        gameOver(true);
    }
    //게임 횟수 초과로 인한 종료
    else if(count < 1){
        gameOver(false);
    }

}

