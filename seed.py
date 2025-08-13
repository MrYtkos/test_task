from opensearchpy import OpenSearch


client = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}],
    http_auth=(),
    use_ssl=False,
    verify_certs=False
)

index_name = "documents"


index_body = {
    "settings": {
        "number_of_shards": 1,
        "number_of_replicas": 0
    },
    "mappings": {
        "properties": {
            "title": {"type": "text"},
            "content": {"type": "text"},
            "content_type": {"type": "keyword"}
        }
    }
}


if not client.indices.exists(index=index_name):
    resp = client.indices.create(index=index_name, body=index_body)
    print("Создание индекса:", resp)
else:
    print("Индекс уже существует")

# Пример документов
docs = [
    {"title": "Первый документ", "content": "Текст первого документа о кошках и собаках", "content_type": "type1"},
    {"title": "Второй документ", "content": "Статья про машины и автоспорт", "content_type": "type2"},
    {"title": "Третий документ", "content": "Рецепт вкусного борща", "content_type": "type3"},
    {"title": "Четвертый документ", "content": "Новости технологий и стартапов", "content_type": "type4"},
]


for i, doc in enumerate(docs, start=1):
    resp = client.index(index=index_name, body=doc)
    print(f"Документ {i} добавлен:", resp["result"])
