# 1. Берем готовый легкий образ nginx как базу
FROM nginx:alpine

# Копируем наш скрипт внутрь контейнера
COPY run.sh /docker-entrypoint.d/run.sh

# Даем скрипту права на выполнение
RUN chmod +x /docker-entrypoint.d/run.sh
