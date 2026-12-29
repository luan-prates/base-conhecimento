---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Desafio Docker Fundamentals"
aula: 7
titulo: "Desafio 6: Cada Ambiente no Seu Lugar"
duracao: ""
status: material
conteudo_id: 1190
video_id: ""
temas: []
---

# Desafio 6: Cada Ambiente no Seu Lugar

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Desafio Docker Fundamentals](pe03-m01-desafio-docker-fundamentals.md)

← [Desafio 5: Onde Está o Bug?](../m01-desafio-docker-fundamentals/pe03-m01-a06-desafio-5-onde-esta-o-bug.md) · [Introdução](../m02-desafio-docker-images/pe03-m02-a01-introducao.md) →

## Conteúdo

Com a adoção crescente de containers, a Rota42 precisa separar seus ambientes de desenvolvimento e homologação, mas tudo ainda está no mesmo arquivo Compose. Isso gera conflitos de configuração e risco de erro ao subir para produção.

Missão:

Alterar o arquivo compose.yaml do desafio anterior e suportar múltiplos arquivos de ambiente.

1. Alterar o arquivo compose para suportar o uso de variáveis de ambiente.
2. Criar dois arquivos .env, um para cada ambiente: 

   - `.dev.env` (ambiente de desenvolvimento).
   - `.homolog.env`(ambiente de homologação).

Entrega:

Entregar o`compose.yml` e os arquivos de ambiente no diretório 06-multiplos-ambientes:

![Estrutura de pastas](../../_materiais/1190-1.png)

---

← [Desafio 5: Onde Está o Bug?](../m01-desafio-docker-fundamentals/pe03-m01-a06-desafio-5-onde-esta-o-bug.md) · [Introdução](../m02-desafio-docker-images/pe03-m02-a01-introducao.md) →
