---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Laravel e configurações"
aula: 4
titulo: "Continuar projeto php no laravel e rodar testes"
duracao: "06:40"
status: transcrita
conteudo_id: 7722
video_id: "edbc2480-82af-4929-8651-29ab6f70303f"
temas: []
---

# Continuar projeto php no laravel e rodar testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Laravel e configurações](f338-m05-laravel-e-configuracoes.md)

← [Extensões do vscode para trabalhar com o laravel](../m05-laravel-e-configuracoes/f338-m05-a03-extensoes-do-vscode-para-trabalhar-com-o-laravel.md) · [Trabalhar com remote container e rodar testes com atalhos](../m05-laravel-e-configuracoes/f338-m05-a05-trabalhar-com-remote-container-e-rodar-testes-com.md) →

## Transcrição

**[00:00]** O que eu vou fazer agora? Eu vou copiar aqueles arquivos que a gente tem, ou seja, aqueles arquivos que a gente fez com PHP puro, e vou trazê-los pra cá, pra dentro do Laravel. Então veja, aqui a gente já tem o diretório source, não preciso copiar porque eu vou arrastar os arquivos pra cá, e também vou arrastar os testes pra cá. Lembrando que o Laravel já traz tudo pronto pra gente pra trabalhar com testes, tá aqui o nosso PHP unit. Lembra aquelas compras que a gente fez manualmente lá? Aqui já tá tudo pronto, então eu acredito que não precisa nem explicar exatamente o que tem que ver. A única diferença assim, de certa forma, que tem esse arquivo aqui pra aquilo que a gente fez, é essa parte aqui onde tem essas configurações do PHP, onde utiliza alguns arquivos, ou seja, utiliza algumas variáveis de ambiente, como por exemplo, appenv, onde depois vai ser teste, lembrando que ele sempre pega essas variáveis de ambiente do arquivo .env, ou do próprio ambiente.

**[00:50]** Se você tiver essa variável de ambiente no próprio ambiente, ou seja, diretamente na máquina onde tá rodando o projeto, automaticamente vai pegar dele, ou seja, da variável de ambiente, não do arquivo .env. É importante ter isso. Então, tem as configurações básicas aqui de testes, eu só vou descomentar isso daqui também, porque a gente vai rodar os testes com o SQLite e o database em memória, porque se eu não passo isso daqui, por default ele vai rodar os dados, ou seja, rodar os testes, pegar o dbconnection, nossa variável default está aqui. Exatamente a nossa dbconnection, vai rodar diretamente o nosso banco. Então, como a gente vai, em alguns momentos, fazer o refresh do database, imagina o tamanho do problema que a gente teria depois. Então, descomento essas duas linhas, e configuração do PHP Unit é isso. E agora, eu vou pausar o vídeo aqui e vou arrastar os arquivos pra cá.

**[01:41]** Pronto, arrastei os arquivos pra cá, então veja que ele é em store.score, temos aqui o nosso domain e o nosso use case. Perfeito. Então, a gente vai rodar os testes aqui, veja que temos o nosso unit, já trouxe os testes também, vou só deletar esse exemplo teste aqui, porque a gente não precisa dele. Beleza. Embora as nossas configurações de teste no PHP Unit já está ok, a gente já sabe como fazer isso. E, está ok. O que a gente tem que fazer agora? Eu tenho que fazer o nosso APS-R4 mapear também, ou seja, fazer o autoload do nosso arquivo do domain store.score, porque o namespace lá, a gente tem o alias. Vamos ver aqui dentro do nosso arquivo composer.json, autoload o APS-R4, e aqui, em qualquer lugar, eu vou incluir também o meu cartão do app. Vamos mapear o nosso core, ou seja, o alias do core, para os arquivos que estão dentro do store.score. Vou dar um ctrl-j. Lembrando que aqui eu estou dentro do nosso container, se você não estiver dentro dele, acessa ele. Então, vou aqui, composer.exec app-bash. Estou lá dentro, agora roda aqui o comando composer.autoload, porque ele vai mapear agora justamente o diretório que a gente acabou de atualizar no nosso composer.json. Perfeito? Vou dar um ctrl-j aqui para fechar. Está ok.

**[03:24]** Posso abrir aqui de novo, porque eu sou projetador, e vamos rodar os nossos testes. Lembrando que eu vou rodar os testes diretamente por aqui, mas depois a gente vai mudar esses testes. Quero ver aqui alguma coisa. Ah, a gente não tem o nosso mocker ainda, falta instalar. Bom, está aberto isso aqui, vou fazer a instalação do mocker. composer.require. E aqui é mocker e mocker. Ele pergunta se eu quero fazer a instalação em ambiente dev, ou seja, não require o dev, porque eu não coloquei a flag em menos ou menos dev, porque eu não encontro o C, pode ser do jeito certo. Vou ter que mapear aqui o meu terminal. Então, eu rodo de novo, acerto de novo.

**[04:19]** composer.require-menos-dev, para instalar ele em, ou seja, aqui no nosso composer.json, nas dependências dev, em require ou dev, aqui. Agora sim, instalou certinho. Perfeito? Se eu tivesse recolhido, não acho erro, mas está ok, está tudo certo. E, o que eu vou fazer então? Eu vou rodar o nosso teste, vamos ver o que está acontecendo. Está tudo certo, se tem algum erro. PHP, aqui eu posso rodar, igual a gente já mapeitou, .barra-vendor.php-unit. Veja que passou certinho, está rodando certinho o nosso teste, mas, o que eu vou utilizar? Eu vou utilizar aqui, o php-artisan-test.

**[05:26]** Eu acho ele melhor, então veja que o próprio artisan te dá uma visão melhor, porque ele subdivide aqui, cada teste por class, e você consegue ver cada método, cada teste que ele rodou, então acho essa visão melhor. E aqui a gente ainda pode, por exemplo, combinar com aquele top, um, trio, ou seja, se por algum motivo, der alguma falha em algum teste, ele para exatamente naquele ponto, então a gente consegue, matando teste por teste. Perfeito? Sobre esse erro aqui, esse erro nesse padrão aqui, não se preocupe ainda, por que? Acho que o meu Vascode, eu vou precisar reiniciar ele, mas o grande ponto aqui nem é isso, eu não posso trocar o teste case aqui, nem para conseguir achar ele.

**[06:11]** Não tem problema, porque eu rastei isso aqui depois, mas enfim, daqui a pouco eu reinicio meu Vascode. A gente vai abrir isso aqui em contexto de container, porque isso aqui vai ser bem interessante, porque a gente vai conseguir usar os atalhos, fazendo dessa forma. Então eu vou deixar, ou seja, o meu projeto, além de estar dentro de um WebWSL, que é dentro de um Linux, ele vai estar dentro do container. Vai ser bem legal, relaxa que depois a gente vai ver isso, vai permitir a gente trabalhar com atalhos para rodar os nossos testes. Então, bora para a próxima aula.

---

← [Extensões do vscode para trabalhar com o laravel](../m05-laravel-e-configuracoes/f338-m05-a03-extensoes-do-vscode-para-trabalhar-com-o-laravel.md) · [Trabalhar com remote container e rodar testes com atalhos](../m05-laravel-e-configuracoes/f338-m05-a05-trabalhar-com-remote-container-e-rodar-testes-com.md) →
