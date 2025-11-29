// Captura dos elementos HTML
let somabtn = document.getElementById("somabtn");
let diferencabtn = document.getElementById("diferencabtn");
let multbtn = document.getElementById("multbtn");
let divbtn = document.getElementById("divbtn");
let resultado = document.getElementById("resultado");

// Eventos
somabtn.addEventListener("click", function () {
    let n1 = Number(document.getElementById("n1").value);
    let n2 = Number(document.getElementById("n2").value);
    soma(n1, n2);
});

diferencabtn.addEventListener("click", function () {
    let n1 = Number(document.getElementById("n1").value);
    let n2 = Number(document.getElementById("n2").value);
    diferenca(n1, n2);
});

multbtn.addEventListener("click", function () {
    let n1 = Number(document.getElementById("n1").value);
    let n2 = Number(document.getElementById("n2").value);
    multiplicacao(n1, n2);
});

divbtn.addEventListener("click", function () {
    let n1 = Number(document.getElementById("n1").value);
    let n2 = Number(document.getElementById("n2").value);
    divisao(n1, n2);
});

// Funções
function soma(n1, n2) {
    let r = n1 + n2;
    resultado.innerHTML = r;
    alert("Resultado da soma: " + r);
}

function diferenca(n1, n2) {
    let r = n1 - n2;
    resultado.innerHTML = r;
    alert("Resultado da subtração: " + r);
}

function multiplicacao(n1, n2) {
    let r = n1 * n2;
    resultado.innerHTML = r;
    alert("Resultado da multiplicação: " + r);
}

function divisao(n1, n2) {
    if (n2 === 0) {
        alert("Erro: divisão por zero!");
        resultado.innerHTML = "Erro: divisão por zero";
        return;
    }
    let r = n1 / n2;
    resultado.innerHTML = r.toFixed(2);
    alert("Resultado da divisão: " + r.toFixed(2));
}
