from opensearchpy import OpenSearch

# Подключение к OpenSearch
client = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}],
    http_auth=(),
    use_ssl=False,
    verify_certs=False
)

INDEX_NAME = "documents"


def search_documents(keyword, content_type_filter=None):
    query = {
        "query": {
            "bool": {
                "must": [
                    {
                        "multi_match": {
                            "query": keyword,
                            "fields": ["title", "content"]
                        }
                    }
                ],
                "filter": []
            }
        }
    }

    if content_type_filter:
        query["query"]["bool"]["filter"].append({"term": {"content_type": content_type_filter}})

    response = client.search(index=INDEX_NAME, body=query)

    results = [
        {
            "title": hit["_source"]["title"],
            "snippet": hit["_source"]["content"][:50]
        }
        for hit in response["hits"]["hits"]
    ]
    return results


if __name__ == "__main__":
    keyword = input("Введите ключевое слово для поиска: ").strip()
    content_type = input("Введите content_type (или оставьте пустым): ").strip() or None

    documents = search_documents(keyword, content_type)
    print(documents)
