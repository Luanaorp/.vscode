// Função principal que gerencia todos os cálculos
function calcular(operacao) {
    const num1 = obterNumero('primeiro-numero');
    const num2 = obterNumero('segundo-numero');
    
    if (!validarEntradas(num1, num2, operacao)) {
        return;
    }
    
    let resultado;
    let mensagem;
    
    switch (operacao) {
        case 'soma':
            resultado = executarSoma(num1, num2);
            mensagem = `Resultado da soma: ${resultado}`;
            break;
        case 'subtracao':
            resultado = executarSubtracao(num1, num2);
            mensagem = `Resultado da subtração: ${resultado}`;
            break;
        case 'multiplicacao':
            resultado = executarMultiplicacao(num1, num2);
            mensagem = `Resultado da multiplicação: ${resultado}`;
            break;
        case 'divisao':
            if (num2 === 0) {
                exibirErro("Erro: divisão por zero!");
                return;
            }
            resultado = executarDivisao(num1, num2);
            mensagem = `Resultado da divisão: ${resultado}`;
            break;
        default:
            exibirErro("Operação inválida!");
            return;
    }
    
    mostrarResultado(resultado, mensagem);
}

// Função para obter e converter números dos inputs
function obterNumero(idElemento) {
    const elemento = document.getElementById(idElemento);
    return parseFloat(elemento.value) || 0;
}

// Função para validar as entradas
function validarEntradas(num1, num2, operacao) {
    if (isNaN(num1) || isNaN(num2)) {
        exibirErro("Por favor, digite números válidos!");
        return false;
    }
    return true;
}

// Funções matemáticas separadas
function executarSoma(a, b) {
    return a + b;
}

function executarSubtracao(a, b) {
    return a - b;
}

function executarMultiplicacao(a, b) {
    return a * b;
}

function executarDivisao(a, b) {
    return (a / b).toFixed(2);
}

// Função para exibir o resultado
function mostrarResultado(valor, mensagem) {
    const displayResultado = document.getElementById('display-resultado');
    displayResultado.textContent = valor;
    displayResultado.style.animation = 'pulse 0.5s ease-in-out';
    
    // Remove a animação após completar
    setTimeout(() => {
        displayResultado.style.animation = '';
    }, 500);
    
    // Exibe alerta com mensagem
    setTimeout(() => {
        alert(mensagem);
    }, 100);
}

// Função para exibir erros
function exibirErro(mensagemErro) {
    const displayResultado = document.getElementById('display-resultado');
    displayResultado.textContent = "ERRO";
    displayResultado.style.color = "#dc2626";
    
    setTimeout(() => {
        displayResultado.style.color = "#7c2d92";
        displayResultado.textContent = "0";
    }, 3000);
    
    alert(mensagemErro);
}

// Adiciona animação CSS dinamicamente
const style = document.createElement('style');
style.textContent = `
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.05); }
        100% { transform: scale(1); }
    }
`;
document.head.appendChild(style);

// Adiciona eventos de teclado para melhor experiência
document.addEventListener('keydown', function(event) {
    if (event.key === 'Enter') {
        calcular('soma');
    }
});

// Limpa o resultado ao focar nos inputs
document.getElementById('primeiro-numero').addEventListener('focus', limparResultado);
document.getElementById('segundo-numero').addEventListener('focus', limparResultado);

function limparResultado() {
    const displayResultado = document.getElementById('display-resultado');
    if (displayResultado.textContent !== '0') {
        displayResultado.textContent = '0';
    }
}
