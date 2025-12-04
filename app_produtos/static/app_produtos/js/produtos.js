// app_produtos/static/app_produtos/js/produtos.js

let produtos = []; // Array que vai armazenar todos os produtos

// Função para formatar o preço para BRL
const formatarPreco = (valor) => {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(valor);
};

// Função para criar o HTML de um card de produto
const criarCardProduto = (produto) => {
    // Usamos produto.fields para acessar os campos serializados do Django
    const fields = produto.fields;

    const produtoId = produto.pk;

    // Converte o preço de string para float para formatação
    const precoFloat = parseFloat(fields.preco);

    return `
        <div class="col-md-6 col-lg-4 fade-in product-item"
             data-descricao="${fields.nome.toLowerCase()} ${fields.descricao.toLowerCase()}">
            <div class="card product-card h-100">
                <img src="${fields.imagem}" class="product-image" alt="${fields.nome}">
                <div class="card-body d-flex flex-column">
                    <span class="product-category">${fields.categoria}</span>
                    <h5 class="card-title product-title">${fields.nome}</h5>
                    <p class="product-description">${fields.descricao}</p>
                    <div class="mt-auto"> <p class="product-price">${formatarPreco(precoFloat)}</p>
                        <p class="product-stock text-muted">
                            Estoque:
                            <span class="badge rounded-pill">${fields.estoque}</span>
                        </p>
                        <a href="/editar/${produtoId}/" class="btn btn-sm btn-outline-secondary mt-2">
                            <i class="bi bi-pencil-square"></i> Editar
                        </a>

                        <a href="/apagar/${produtoId}/" class="btn btn-sm btn-outline-danger mt-2">
                            <i class="bi bi-trash"></i> Apagar
                        </a>
                    </div>
                </div>
            </div>
        </div>
    `;
};

// Função principal para renderizar a lista
const renderizarProdutos = (produtosParaRenderizar) => {
    const listaProdutosDiv = document.getElementById('listaProdutos');
    const totalProdutosSpan = document.getElementById('totalProdutos');
    const loadingDiv = document.getElementById('loading');
    const mensagemVazioDiv = document.getElementById('mensagemVazio');

    // Esconde o loading e a mensagem de vazio
    loadingDiv.classList.add('d-none');
    mensagemVazioDiv.classList.add('d-none');
    listaProdutosDiv.innerHTML = '';

    if (produtosParaRenderizar.length === 0) {
        mensagemVazioDiv.classList.remove('d-none');
    } else {
        // Gera o HTML de todos os cards
        const htmlProdutos = produtosParaRenderizar.map(criarCardProduto).join('');
        listaProdutosDiv.innerHTML = htmlProdutos;
    }

    // Atualiza o contador
    totalProdutosSpan.textContent = produtosParaRenderizar.length;
};

// Função para aplicar o filtro
const filtrarProdutos = () => {
    const termo = document.getElementById('filtroDescricao').value.toLowerCase();

    if (!termo) {
        // Se o termo estiver vazio, mostra todos
        renderizarProdutos(produtos);
        return;
    }

    // Filtra no array JavaScript
    const produtosFiltrados = produtos.filter(produto => {
        const fields = produto.fields;
        const textoBusca = `${fields.nome} ${fields.descricao} ${fields.categoria}`.toLowerCase();
        return textoBusca.includes(termo);
    });

    renderizarProdutos(produtosFiltrados);
};

// Event Listeners
document.addEventListener('DOMContentLoaded', () => {
    // 1. Carrega os dados do Django (a variável 'PRODUTOS_DATA' deve ser definida no template)
    try {
        // JSON.parse converte a string JSON que veio do Django em um array JavaScript
        produtos = JSON.parse(document.getElementById('produtos-data').textContent);
    } catch (e) {
        console.error("Erro ao carregar dados dos produtos:", e);
        // Se houver erro, inicializa como array vazio para evitar falhas
        produtos = [];
    }

    // 2. Renderiza todos os produtos na inicialização
    renderizarProdutos(produtos);

    // 3. Adiciona o evento de digitação para filtrar
    const filtroInput = document.getElementById('filtroDescricao');
    filtroInput.addEventListener('input', filtrarProdutos);

    // 4. Adiciona o evento para limpar o filtro
    document.getElementById('limparFiltro').addEventListener('click', () => {
        filtroInput.value = '';
        filtrarProdutos(); // Chama o filtro para renderizar tudo
        filtroInput.focus();
    });
});