---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Mais recursos de Deploy no Kubernetes"
aula: 13
titulo: "Readiness Probes - TCP"
duracao: "02:56"
status: transcrita
conteudo_id: 716
video_id: "3b0dac3d-2bb4-433b-83d5-4921ca294c69"
temas: []
---

# Readiness Probes - TCP

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Mais recursos de Deploy no Kubernetes](dp06-m08-mais-recursos-de-deploy-no-kubernetes.md)

← [Readiness Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a12-readiness-probes-exec.md) · [Startup Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a14-startup-probes-introducao.md) →

## Transcrição

**[00:00]** Bom, para trabalhar com o TCP é a mesma estrutura, certo? É a mesma forma lá do Liveness, onde eu vou trocar aqui também, vou botar lá o GoProxy, certo? Botando aqui 0.1 e aqui eu vou tirar o ARX, certo? Opa! Tirar aqui o ARX. certo? opa, tirar aqui o args, vou tirar aqui o command na USEC e vou colocar o TCP socket e a porta vai ser aqui no caso a 8080 e aqui eu vou mudar também pra 8080 e aqui eu posso manter esses carinhos deixa eu tirar só esse comand aqui beleza e a gente pode atualizar aqui no caso ele vai ficar como red opa vai ficar como red direto né beleza língua presa aqui prendeu embolou aqui a parada Mas olha lá, ele já vai rodar aqui E ele vai ficar como Ready direto, por quê?

**[01:09]** Porque ele está aqui pingando na porta 80 E aí de boa, vai receber ali a resposta Se eu colocar aqui 81, 81 Vou botar aqui um Apply Certo? Ele vai ficar como not ready direto, aqui ó, ele tá aqui direto como not ready, né? Ele não tá pronto e aí ele vai, né? Ficar aqui direto rodando dessa forma, porque eu botei a porta errada. Inclusive, ó, você percebe que como eu atualizei a aplicação enquanto esse cara não fica como ready né como ele não fica pronto aplicação antiga ela não muda tá vendo isso é muito legal porque eu garanto que eu vou ter aqui a resiliência da minha aplicação se eu vir aqui e mudar para 8080 de novo e aplicar esse cara aí ele vai fazer alteração lá da minha aplicação e olha ele consegue rodar ele substitui a versão então o kubernetes ele não vai substituir a versão antiga da nossa aplicação enquanto enquanto eu não tiver a nova versão como Ready.

**[02:25]** Se eu vir aqui de novo e colocar 8181, dessa forma aqui, e aplicar, botando Watch de novo, ele mantém até que esse cara fique pronto. Ele não vai ficar pronto nunca, porque eu coloquei aqui a porta errada então ele não vai atualizar para a nova versão cai são recursos e ver que é um recurso que dá garantia de resiliência para sua aplicação

---

← [Readiness Probes - EXEC](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a12-readiness-probes-exec.md) · [Startup Probes - Introdução](../m08-mais-recursos-de-deploy-no-kubernetes/dp06-m08-a14-startup-probes-introducao.md) →
