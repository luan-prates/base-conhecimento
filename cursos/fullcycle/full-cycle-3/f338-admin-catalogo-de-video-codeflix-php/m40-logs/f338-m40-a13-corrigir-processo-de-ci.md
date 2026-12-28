---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 13
titulo: "Corrigir processo de ci"
duracao: "03:06"
status: transcrita
conteudo_id: 10459
video_id: "17f65f8b-a765-4376-9b6a-4ac9665f3a00"
temas: []
---

# Corrigir processo de ci

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Enviar logs do laravel para o logstash com udp](../m40-logs/f338-m40-a12-enviar-logs-do-laravel-para-o-logstash-com-udp.md) · [Instalar e configurar o laravel octane](../m41-build/f338-m41-a01-instalar-e-configurar-o-laravel-octane.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo de volta. Mais uma vez, eu volto do futuro, dessa vez para corrigir algo que passou batido. Na verdade, é um pequeno vacilo. Se eu rodo os meus testes aqui, vou dar aqui os testes, veja que localmente estão todos passando com sucesso, está tudo ok. Vou só terminar de guardar aqui, veja que rodou tudo certinho, tudo bonitinho, perfeito. E assim tem que ser. Mas, se eu abro aqui o GitHub, vou mostrar aqui, eu clico em Actions, veja que devido a nossas últimas atualizações, falhou. E é bom entender por que que falhou. O que que acontece? Como as nossas configurações, como as nossas configurações que a gente fez, a gente mudou o driver que manda os logs, por default, ele está mandando para, a gente conferir aqui, CTRL J, fechar aqui, abre nosso arquivo .env, ele está mandando para stack. E o que que isso significa? Como a gente já viu, se eu olhar aqui nossos logs, quando utilizo o canal stack, por default, automaticamente, a gente colocou para mandar para o lockstash e para daily. Então, o que que acontece? Lá no nosso GitHub Actions, ele está tentando mandar para esse cara aqui, mas, não vai funcionar, porque esse roxo aqui não vai estar respondendo, essa porta não vai estar respondendo, a gente não tem nenhum mock para isso, não faz sentido. Então, o que que a gente pode fazer? Quando rodar os testes, eu falo, olha, pode utilizar um single file, não tem problema, ou, utiliza um daily, tanto faz, tanto faz single ou daily. Então, o que que eu tenho que fazer? Eu tenho que

**[01:41]** colocar o valor dessa variável, logChannel. E como que eu faço para rodar apenas para os testes? Muito simples, abro aqui o nosso arquivo do PHP Unit, e aqui nossas variáveis, eu duplico essa linha, e agora, basta simplesmente colocar logChannel, com o valor de single, vou copiar aqui para não ter nenhum tipo de erro, então single, ok, perfeito, agora aqui eu soubo a correção, faço um fix, vou subir isso aqui para o GitHub, e vamos ver o que que vai acontecer. Agora o pedido vai passar, uma correção simples, extremamente simples, rodando aqui, e vamos simplesmente aguardar passar pela nossa esfera de CI.

**[02:49]** Aguardei um tempinho aqui, e veja que passou. Veja, era uma solução simples, na realidade foi um pequeno vacilo, porque quando eu fiz as alterações, eu não corri no GitHub, e deu uma conferida para ver se realmente estava passando. Então fiz essa pequena correção, e o nosso projeto agora está tudo ok. Então é isso aí, e bora!

---

← [Enviar logs do laravel para o logstash com udp](../m40-logs/f338-m40-a12-enviar-logs-do-laravel-para-o-logstash-com-udp.md) · [Instalar e configurar o laravel octane](../m41-build/f338-m41-a01-instalar-e-configurar-o-laravel-octane.md) →
