FROM php:8.2-apache

RUN apt-get update \
    && apt-get install -y --no-install-recommends libpng-dev libjpeg62-turbo-dev libfreetype6-dev fonts-dejavu-core ca-certificates \
    && docker-php-ext-configure gd --with-freetype --with-jpeg \
    && docker-php-ext-install -j"$(nproc)" gd opcache \
    && rm -rf /var/lib/apt/lists/*

RUN a2enmod rewrite headers expires deflate \
    && sed -ri 's/AllowOverride None/AllowOverride All/g' /etc/apache2/apache2.conf \
    && sed -ri 's/^ServerTokens .*/ServerTokens Prod/; s/^ServerSignature .*/ServerSignature Off/' /etc/apache2/conf-available/security.conf \
    && echo 'umask 0002' >> /etc/apache2/envvars \
    && printf 'expose_php = Off\ndisplay_errors = Off\nlog_errors = On\nmemory_limit = 256M\n' > /usr/local/etc/php/conf.d/zz-freeicons.ini

ENV FREEICONS_STORE_DIR=/var/www/storage

COPY catalog/icon-catalog.csv /var/www/catalog/icon-catalog.csv
COPY site/ /var/www/html/

RUN php -r "require '/var/www/html/inc/bootstrap.php'; nn_index();" \
    && mkdir -p /var/www/storage /var/www/html/cache \
    && chown -R www-data:www-data /var/www/storage /var/www/html/cache

VOLUME /var/www/storage

EXPOSE 80
