---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Genre API"
aula: 2
titulo: "Errata: Import path"
duracao: ""
status: material
conteudo_id: 12458
video_id: ""
temas: []
---

# Errata: Import path

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Genre API](f341-m09-genre-api.md)

← [Corrigindo import path](../m09-genre-api/f341-m09-a01-corrigindo-import-path.md) · [Criando genre app](../m09-genre-api/f341-m09-a03-criando-genre-app.md) →

## Conteúdo

- Os imports estão inconsistentes para módulos do projeto Django e do Core
 - Renomear apps para src.django_project.*
 - settings.py
 - AppConfig (apps.py)
 - Isso vai fazer com que os imports fiquem mais consistents
 - Procurar por todos imports de "django_project." e trocar para "src.django_project."
 - Commit:[http://https://github.com/gcrsaldanha/codeflix-catalog-admin/commit/77517848b94d39212f63e5d8984b4be83ff432d8](http://https://github.com/gcrsaldanha/codeflix-catalog-admin/commit/77517848b94d39212f63e5d8984b4be83ff432d8)

---

← [Corrigindo import path](../m09-genre-api/f341-m09-a01-corrigindo-import-path.md) · [Criando genre app](../m09-genre-api/f341-m09-a03-criando-genre-app.md) →
