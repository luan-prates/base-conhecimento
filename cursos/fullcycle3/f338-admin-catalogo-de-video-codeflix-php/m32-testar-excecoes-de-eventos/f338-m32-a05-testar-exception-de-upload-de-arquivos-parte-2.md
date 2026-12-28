---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testar exceções de eventos"
aula: 5
titulo: "Testar exception de upload de arquivos parte 2"
duracao: "02:05"
status: transcrita
conteudo_id: 9146
video_id: "da2c9433-6916-487c-8caf-18982169ef55"
temas: []
---

# Testar exception de upload de arquivos parte 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testar exceções de eventos](f338-m32-testar-excecoes-de-eventos.md)

← [Testar exception de upload de arquivos parte 1](../m32-testar-excecoes-de-eventos/f338-m32-a04-testar-exception-de-upload-de-arquivos-parte-1.md) · [Testar exception de eventos](../m32-testar-excecoes-de-eventos/f338-m32-a06-testar-exception-de-eventos.md) →

## Transcrição

**[00:00]** depois de pensar bastante aqui, finalmente descobri o problema aqui o evento está disparando certinho, o problema não está aqui tudo isso, deixar aqui o nosso eventis então que o nosso stub está certo e o grande problema é porque aqui eu não importei o nosso upload stub e o nosso Inteligencia ignora os erros aqui dos testes não é por isso vou rodar esse teste de novo, CTRL-ALT-R e veja que é o que agora é o nosso dd erros simples eles tomam um tempo fácil para a gente show, new, exception, magic upload, file se eu rodar de novo ainda vai continuar, não falhando, mas as versões agora a gente tem que mudar porque eu tenho que jogar isso dentro de um bloco try cat jogar tudo isso dentro de um try vai disparar a exception certinho para a gente então aqui é o nosso bloco try, eu jogo isso e não dispara a exception, eu passo um dis acerto, show e passo um false, para falhar mesmo e disparou a exception, que é o que vai acontecer a quantidade de exceptions no banco tem que ser igual a zero CTRL-ALT-R e passou, deu super certo foi algo simples, está tudo perfeito deixa eu inclusive testar, jogar isso no constructor e ver se continua funcionando construct, eu vou fazer esse event dentro do constructor se não funcionar eu deixo o efeito aqui e está tranquilo também

**[01:41]** eu jogo isso dentro do constructor, vou rodar esse teste de novo, CTRL-ALT-R está passando vou rodar um CTRL-ALT-F para rodar todos os testes do arquivo passou também, e para desencarregar a inconsciência CTRL-ALT-L para passar todos os nossos testes, vamos ver se vai passar, acredito que sim e passou perfeitamente, então é isso aí e bora para a nossa próxima aula

---

← [Testar exception de upload de arquivos parte 1](../m32-testar-excecoes-de-eventos/f338-m32-a04-testar-exception-de-upload-de-arquivos-parte-1.md) · [Testar exception de eventos](../m32-testar-excecoes-de-eventos/f338-m32-a06-testar-exception-de-eventos.md) →
