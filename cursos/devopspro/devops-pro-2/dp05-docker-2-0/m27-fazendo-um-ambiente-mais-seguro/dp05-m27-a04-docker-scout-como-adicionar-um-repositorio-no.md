---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 4
titulo: "Docker Scout - Como adicionar um repositório no Docker Scout"
duracao: "04:43"
status: transcrita
conteudo_id: 595
video_id: "568942b3-88d4-4862-b1b2-a0cba817c446"
temas: []
---

# Docker Scout - Como adicionar um repositório no Docker Scout

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Docker Scout - Verificação Simples de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a03-docker-scout-verificacao-simples-de-imagem.md) · [Docker Scout - Primeira melhoria na imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a05-docker-scout-primeira-melhoria-na-imagem.md) →

## Transcrição

**[00:00]** Pronto, aqui ó, tirei a imagem, né? Agora a gente tem aqui duas, posso colocar mais uma sem ter que fazer ali o plano, pagar pelo Docker Scout. E então agora, o que eu vou fazer? Eu vou subir aqui a imagem pra um repositório lá no meu Docker Hub. Então eu vou executar aqui, docker image.js, tá aqui ó, o kubedev imagem caótica, e eu vou subir esse cara com o docker image.js tá aqui, ó, o kubedev imagem caótica e eu vou subir esse cara com o docker first, vou subir pro kubedev mesmo tenho lá minha organização kubedev.io e aí vai funcionar de boa, coloco aqui, v1, beleza ele vai subir aqui a imagem, é claro que ele só vai subir as camadas que são novas, no caso aqui o projeto é baseado no Node então ele não vai subir, já identificou ali e não sobe beleza, agora se eu vir aqui, entrar em hub.docker.com tá lá, ah não, aqui tá aqui o Fabrício Veronese mas se eu vir aqui em kubedev.io tá lá, aqui, imagem caese, mas se eu vir aqui em Kubedev.io, está lá. Aqui, imagem caótica.

**[01:06]** Se eu entrar aqui, está aqui a tag da imagem que eu acabei de subir. E para adicionar esse repositório aqui, o repositório imagem caótica do Kubedev.io no Docker Scout, eu tenho que vir aqui em séries, configurações, e aqui eu já tenho como habilitar. Docker Scout e Image Analyzer. Aí ele vai adicionar aqui esse repositório no Docker Scout. E aí todas as versões que eu colocar aqui da imagem vai passar pelo processo de scan. Só vir aqui e botar em Save. processo de escândalo só vir aqui e botar em save mas essa é uma das formas que eu tenho de adicionar um repositório no docker scout eu posso fazer isso também via linha de comando então aqui eu não vou salvar porque eu salvando aqui ele já vai vir para cá direto eu vou cancelar e eu vou fazer aqui via linha de comando para você ver as duas possibilidades para adicion aqui via linha de comando para você ver as duas possibilidades.

**[02:05]** Para adicionar via linha de comando, eu executo aqui docker scout repo enable para poder adicionar o meu repositório. Vou colocar aqui a organização, no caso vai ser kubedev.io e eu vou colocar aqui o meu repositório posso até copiar aqui né direto não é para não fazer besteirinha colo aqui executo e aí ele vai adicionar o repositório direto lá no docker scout agora abriu beleza já mostra ó, que eu posso acessar, certo? Se eu pegar aqui a URL direto, ele já vai mostrar aqui pra mim, ó, os repositórios que eu tenho, quais estão habilitados, inclusive já tá aqui, ó, Scout Analyze Ativo, e se eu vir aqui, ó, em Imagens, de novo, ele vai tá aqui no Docker Scout, no caso aqui, cadê? Imagem está aqui, ó.

**[03:07]** Imagem caótica. No caso, ó, ele veio direto pra organização Cubi.dvo. Aquelas minhas duas imagens que estavam antes aqui, ó, Fabrício Veronese, vão estar aqui, ó. É importante você ver que eu tô, ó, em organizações diferentes. Mas, na hora de cobrar conta o total então eu preciso tirar daqui ó então Fabrício Veronese eu tenho aqui duas imagens e na minha organização Kubidev.io eu tenho aqui uma imagem a URL muda é importante você ter isso em mente então se você tem várias organizações, tem que tomar cuidado com isso. Se a sua conta faz parte de várias organizações, você tem que visualizar isso, tá? Se preocupar nesse sentido, certo?

**[03:56]** Mas tá aqui. Agora eu tenho a minha imagem sendo escaneada direto com o serviço do Docker Scout. Eu também consigo ver essas informações de vulnerabilidade direto lá no Docker Hub. Aqui eu não tinha atualizado, inserido aqui. Se eu atualizar aqui a minha página, ele agora vai estar aqui mostrando que está habilitado. Se eu vir aqui em imagem caótica, ele vai mostrar aqui também as informações de vulnerabilidade. E aí eu consigo começar a trabalhar aqui com o Docker Scout. Vamos começar a entender mais sobre essa análise no próximo vídeo.

---

← [Docker Scout - Verificação Simples de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a03-docker-scout-verificacao-simples-de-imagem.md) · [Docker Scout - Primeira melhoria na imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a05-docker-scout-primeira-melhoria-na-imagem.md) →
