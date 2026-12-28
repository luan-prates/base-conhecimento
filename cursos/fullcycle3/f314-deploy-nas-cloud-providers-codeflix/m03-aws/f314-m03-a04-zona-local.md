---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 4
titulo: "Zona local"
duracao: "01:55"
status: transcrita
conteudo_id: 11588
video_id: "06569d5c-96eb-4817-a253-583d270a2353"
temas: []
---

# Zona local

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [Zona disponibilidade](../m03-aws/f314-m03-a03-zona-disponibilidade.md) · [Wavelength](../m03-aws/f314-m03-a05-wavelength.md) →

## Transcrição

**[00:00]** Show de bola, eu falei aí que a zona de disponibilidade, ela tem uma distância entre uma e outra de pelo menos 100 quilômetros. Mas quando a gente fala de aplicações que precisam ter uma rápida taxa de resposta, uma rápida velocidade de resposta, uma baixa latência, pode ser que essa distância comprometa a experiência do usuário e da aplicação do produto. E é aí que entra um outro elemento de distribuição da AWS, que é a zona local. A zona local são pequenos locais de infraestrutura da AWS, onde se diminui essa distância para que você consiga ter uma taxa de resposta muito menor, uma latência muito mais baixa.

**[00:47]** Então, se você quer trabalhar com aplicações que demandam isso, como por exemplo, jogos, aplicativos, serviços de streaming, faz sentido você trabalhar com zona local. Não são todas as regiões da AWS que possuem zona local. Por exemplo, se eu vir aqui no Brasil, eu não tenho zona local, só tenho zona de disponibilidade. Na América do Norte, quando eu venho na Virgínia, aí sim eu tenho zonas locais aqui para poder trabalhar. Quando eu falo aqui em Oregon, eu também, Oregon, eu tenho aqui também sete zonas locais. Então, não são todas as áreas, todas as regiões da AWS que possuem uma zona local. Mas, se você quer ter um tempo de resposta menor e existe essa zona local disponível na região que você está trabalhando, faz sentido você utilizar. É importante também um outro ponto. Não são todos os serviços da AWS que eu tenho disponível na zona local. Então, isso você tem que analisar também.

---

← [Zona disponibilidade](../m03-aws/f314-m03-a03-zona-disponibilidade.md) · [Wavelength](../m03-aws/f314-m03-a05-wavelength.md) →
