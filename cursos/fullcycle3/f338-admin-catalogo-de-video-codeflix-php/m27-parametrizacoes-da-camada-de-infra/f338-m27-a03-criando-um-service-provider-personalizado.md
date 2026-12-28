---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Parametrizações da camada de Infra"
aula: 3
titulo: "Criando um service provider personalizado"
duracao: "02:54"
status: transcrita
conteudo_id: 8820
video_id: "c75ac121-62aa-470d-8559-bd482b991f2e"
temas: []
---

# Criando um service provider personalizado

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Parametrizações da camada de Infra](f338-m27-parametrizacoes-da-camada-de-infra.md)

← [Criando as classes concretas do módulo de infraestrutura](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a02-criando-as-classes-concretas-do-modulo-de.md) · [Inversão de dependência no laravel](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a04-inversao-de-dependencia-no-laravel.md) →

## Transcrição

**[00:00]** o que a gente pode fazer também que vai ficar mais interessante que é o seguinte a gente acabou de criar na aula passada as nossas classes concretas que implementam a nossa interface beleza tá legal é tudo se ganha a mesma linha mas perceba o seguinte, se a gente olhar aqui na gapp providers, a gente está jogando tudo dentro do nosso app service provider beleza tá ok, mas pensa o seguinte, a gente sempre tem que pensar na aplicação que ela vai ganhar corpo, ou seja, ela vai escalar, então se ela vai escalar e eu estou jogando todos os meus providers aqui dentro, pode ficar meio confuso depois, que eu confundo coisas do app, coisas do nosso CleanArch, do DDD, então o que é interessante a gente fazer o que nós podemos fazer, criar um provider específico para fazer esses binds aqui pra gente, bem simples, vou dar um ctrl j aqui, vou então criar um novo provider, comanda php artisan make .provider, eu vou chamar ele, por exemplo, de CleanArch, de arquitetura limpa, pode ser qualquer nome, pode ser o nome do seu web por exemplo, no caso, um micro encoder de vídeo, não micro encoder de vídeo, mas micro catálogo de admin, pode ser o nome que você quiser, talvez o nome do app mesmo faz sentido, mas eu vou deixar bem claro aqui que é um provider para trabalhar com as nossas questões de inversão de dependência, de arquitetura limpa, então CleanArch service provider, é a mesma encletura de nomes aqui, eu deixo todos terminam com o sufixo service provider, então criamos o nosso novo provider do nosso CleanArch, aí eu vou pegar tudo que está no nosso app, tudo que está nesse registro aqui, e jogo pra lá, vou dar um ctrl x aqui, salvo isso, e jogo pra cá, para o registro do nosso CleanArch, tem que importar, importar esses caras aqui

**[01:43]** dou um ctrl x em tudo isso maravilha, e uma vez que a gente criou o nosso provider, o que nós temos que fazer agora? a gente tem que vir aqui e registrar ele, então a gente vem aqui dentro de app, não é de app, é de config, aqui dentro de app, é o app de config e aqui embaixo nós temos todos os nossos providers aqui, providers aqui você declara os providers de pacotes, de teclas, mas o Laro já faz por default isso e aqui, nossos custom service providers, vamos colocar aqui, ou seja, os providers da nossa aplicação, então vamos colocar o nosso provider aqui dentro de app, providers providers, com o nome de CleanArch service provider fiz isso, a gente já declara o nosso provider, pra ver se não passou nenhum erro, ou seja, se não ficou nenhum bugzinho, se alguma coisa ficou errada ali, pega a piaça, teste passou, tudo ok, então é isso aí, e bora pra nossa próxima aula

---

← [Criando as classes concretas do módulo de infraestrutura](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a02-criando-as-classes-concretas-do-modulo-de.md) · [Inversão de dependência no laravel](../m27-parametrizacoes-da-camada-de-infra/f338-m27-a04-inversao-de-dependencia-no-laravel.md) →
