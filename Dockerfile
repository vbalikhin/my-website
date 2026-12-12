# 1. Берем готовый легкий образ nginx как базу
FROM nginx:alpine

# Копируем наш скрипт внутрь контейнера
COPY index.html /usr/share/nginx/html/index.html

EXPOSE 80
