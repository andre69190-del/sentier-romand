# Sentier Romand – statische App für Coolify (sentier.arndt-software.de -> Port 80)
FROM nginx:alpine
RUN rm -f /etc/nginx/conf.d/default.conf
COPY deploy/nginx-container.conf /etc/nginx/conf.d/sentier.conf
WORKDIR /usr/share/nginx/html
COPY index.html impressum.html datenschutz.html sw.js manifest.json icon.svg icon-192.png icon-512.png robots.txt sitemap.xml ./
COPY fonts ./fonts
COPY ocr ./ocr
EXPOSE 80
