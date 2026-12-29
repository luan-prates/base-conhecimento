---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 12
titulo: "Trivy - Inventário de softwares instalados (SBOM)"
duracao: "03:48"
status: transcrita
conteudo_id: 603
video_id: "448feffd-abcf-4df6-991a-460c74fec91f"
temas: []
---

# Trivy - Inventário de softwares instalados (SBOM)

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Trivy - Scan de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a11-trivy-scan-de-imagem.md) · [Assinatura de Imagem - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a13-assinatura-de-imagem-introducao.md) →

## Conteúdo

Documentação:
 https://aquasecurity.github.io/trivy/v0.48/docs/supply-chain/sbom/

## Transcrição

**[00:00]** Agora vamos ver como criar a nossa lista de pacotes que fazem parte da nossa imagem. O Software Bill of Material. No Docker Scout eu consigo verificar todos esses pacotes de todas as imagens que eu tenho lá cadastrada no Docker Scout. Eu consigo ter ali inventariado tudo num local único. Verificando quais imagens que trabalham com cada pacote. Verificar se tem vulnerabilidade. tudo num local único, verificando quais imagens que trabalham com cada pacote, verificar se tem vulnerabilidade e por aí vai. Tem uma gestão muito mais simplificada e unificada. Aqui, no caso, eu vou verificar o S-Boom de cada imagem. Então, eu vou ter a lista, vou ter o inventário de cada imagem separadamente. Mas, cara, aí vai essa sua escolha utilizar o Triv ou o Docker Scout.

**[00:48]** No caso aqui você não vai ter despesa, não vai ter custo, nada disso. Depois você pode até pegar ali criar um script pra pegar ali cada um desses outputs e unificar num outro lugar. Enfim, brother, cara, com arquivo e código o céu é o limite mas pra fazer isso eu vou utilizar aqui o comando triv image, certo? cadê aqui, ó, format eu vou fazer o seguinte, eu vou abrir aqui na documentação porque inclusive a documentação, ela me dá aqui o output eu posso utilizar o cyclone DX ou SPDX que são dois formatos do S-BOOM que você pode utilizar e aí brother como eu falei com arquivo ou com arquivo e código o céu é o limite é então aqui ó o comando é o triv image você define o o formato, bota o output e coloca a imagem.

**[01:46]** Eu vou fazer o seguinte, para ficar mais fácil, vou pegar aqui o comando. Deixa eu ver aqui, dá um clear. Vou colocar aqui e aí eu coloco a minha imagem. Eu vou colocar aqui em result, eu vou botar result spdx, para ficar melhor aqui, certo? E aí eu vou colocar agora a imagem, que vai ser o kubedev.io barra imagem caótica, certo? No caso, eu vou botar aqui o v5. Executo, ele vai gerar o output lá para mim. Se eu vir aqui, cadê, cadê? Aqui, result sp Result, SP DXF, e aí eu tenho aqui, ó, o inventário de tudo que tá relacionado a essa imagem. Eu consigo também utilizar o outro formato. Deixa eu botar aqui.

**[02:39]** Botar aqui, ó. Beleza. Pegar aqui o outro formato, que é o Cic dx na beleza executa aqui e aí ele a no caso eu tenho que botar o outro arquivo aqui né Opa botar aqui é a cyclone, certo? Aqui no caso, eu vou colocar também o JSON, o outro. Beleza, gerou aqui para mim. E aí eu tenho aqui os dois formatos que eu posso trabalhar. Como eu disse, você precisa definir o qual que você vai trabalhar, com o Trimble ou com o Docker Scout. O Docker Scout vai ajudar na centralização automática você não vai ter que se preocupar em implementar nada aqui você provavelmente vai ter aí um trabalho de pegar esse arquivo armazenar numa base de dados fazer uma tratativa e tal ou simplesmente verificar aqui pontualmente caso você precise aí a escolha é sua mas você tem a possibilidade de fazer isso tanto no docker scout quanto no triv

---

← [Trivy - Scan de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a11-trivy-scan-de-imagem.md) · [Assinatura de Imagem - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a13-assinatura-de-imagem-introducao.md) →
