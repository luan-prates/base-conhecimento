---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Laravel e configurações"
aula: 6
titulo: "Acessar banco com mysql workbench"
duracao: "03:09"
status: transcrita
conteudo_id: 7724
video_id: "5f00ecb5-9d3c-40bd-b5f4-8bac853233ca"
temas: []
---

# Acessar banco com mysql workbench

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Laravel e configurações](f338-m05-laravel-e-configuracoes.md)

← [Trabalhar com remote container e rodar testes com atalhos](../m05-laravel-e-configuracoes/f338-m05-a05-trabalhar-com-remote-container-e-rodar-testes-com.md) · [Corrigir erro mockery php intelephense](../m05-laravel-e-configuracoes/f338-m05-a07-corrigir-erro-mockery-php-intelephense.md) →

## Transcrição

**[00:00]** O que eu vou mostrar a fazer agora? Agora a gente vai então conectar o banco de dados simplesmente pra gente ter uma referência aqui visual do nosso banco. No caso que eu estou utilizando o banco de dados MySQL e nosso banco de dados está definido aqui no nosso arquivo Docker Compose. Temos aqui o nosso DB que sobra o banco de dados, já criou um banco de dados certinho pra gente e eu estou expondo na minha máquina local a porta 3306, ele está escutando a porta 3306 do container, legal. Então a partir dessa porta eu consigo acessar esse banco de dados. Vamos utilizar aqui o MySQL ArchBench, obviamente você pode utilizar outro caso você tenha experiência com outro. Vamos ele aqui agora com o nome de processadminpedios. Eu coloco o seu pixelado, 127.0.0.1, 127.0.0.1, a porta 3306, usuário root, que é a sua usada aqui do lado, e a senha root também. Vou armazenar aqui a senha, deu certo, beleza, salvo aqui, vou abrir, vamos ver se tem nosso banco de dados, tem o banco de dados e a partir de agora a gente consegue então trabalhar nesse cara daqui. Aqui por exemplo, se você já quiser testar, pode abrir aqui o seu terminal, CTRL J, o nosso terminal aqui, e já temos o nosso arquivo de migrations do Laravel Default, esse users, a gente nem vai precisar desse users, nada do tipo, posso até deletar

**[01:44]** isso pra não gerar confusão, porque questão de autenticação, esse process aqui vai cuidar disso, vou até deletar tudo isso pra não ter confusão, mas eu vou criar aqui só pra mostrar que está conectado certinho, então se eu voltar aqui no PHP, migrate, atualiza aqui e aqui tudo está aberto, então veja que o nosso projeto está conectado ao banco certinho e eu consigo acessar ele através do nosso MySQL master arquibento, os nossos usuários, enfim, está ok. Agora eu vou deletar isso daqui, vou deletar meu model user ali porque eu não vou precisar dele, vou deixar ele aqui porque depois tem uma questão de autenticação e talvez, talvez eu utilizo ele, embora nesse caso aqui, esse model que muita gente chama de entidade, esse caso aqui está sim ligado à tabela do banco, eu vou deletar ele aqui simplesmente pra não gerar dúvidas, o nosso diretor model user ali vazio, simplesmente ele tem o nosso recorde de migrations e a gente está zeradinho, vou deletar aquelas tabelas do banco lá, o servidor pode dar um drop no meu banco, criar ele de novo, mas enfim, é isso aí que eu queria mostrar, como acessar o banco de dados e ver se a nossa aplicação realmente está conectada corretamente ao banco, é isso aí e bora pra próxima aula.

---

← [Trabalhar com remote container e rodar testes com atalhos](../m05-laravel-e-configuracoes/f338-m05-a05-trabalhar-com-remote-container-e-rodar-testes-com.md) · [Corrigir erro mockery php intelephense](../m05-laravel-e-configuracoes/f338-m05-a07-corrigir-erro-mockery-php-intelephense.md) →
