# 1. Берем готовый легкий образ nginx как базу
FROM nginx:alpine

# Копируем наш скрипт внутрь контейнера
COPY index.html /usr/share/nginx/html/index.html
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80
