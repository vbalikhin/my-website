#!/bin/sh
# Если переменная USER_NAME не задана, используем значение по умолчанию
NAME=${USER_NAME:-"Неизвестный пользователь"}

# Создаем index.html на лету
echo "<!DOCTYPE html>
<html>
<head>
    <meta charset='UTF-8'>
    <title>DevOps</title>
</head>
<body style='background-color: #282c34; color: white; text-align: center; font-family: sans-serif; padding-top: 50px;'>
    <h1>Привет, $NAME! 👋</h1>
    <p>Этот контейнер настроен через переменные окружения.</p>
</body>
</html>" > /usr/share/nginx/html/index.html

exec nginx -g 'daemon off;'
