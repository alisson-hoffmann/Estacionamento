from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-ukg($5ua9sjz3=gdxw!&t0xi#a(tt&ysbq!+5#p-p2(n_(9741'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'unfold',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'estacionamento.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'estacionamento.wsgi.application'


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'estacionamento',
        'USER': 'postgres',
        'PASSWORD': 'unidavi',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


LANGUAGE_CODE = 'pt-br'

TIME_ZONE = 'America/Sao_Paulo'

USE_I18N = True

USE_TZ = True

STATIC_URL = 'static/'


from django.urls import reverse_lazy

UNFOLD = {
    "SITE_TITLE": "Estacionamento",
    "SITE_HEADER": "Estacionamento",
    "SITE_SUBHEADER": "Vagas",
    "SITE_SYMBOL": "speed",
    "SIDEBAR": {
        "show_search": False,
        "show_all_applications": False,
        "navigation": [
            {
                "title": "Operação",
                "separator": True,
                "collapsible": True,
                "icon": "table",
                "items": [
                    {
                        "title": "Estacionamento",
                        "icon": "garage_check",
                        "link": reverse_lazy("admin:app_estacionamento_changelist"),
                    },
                ],
            },
            {
                "title": "Cadastro",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Cliente",
                        "icon": "person",
                        "link": reverse_lazy("admin:app_cliente_changelist"),
                    },
                    {
                        "title": "Carro",
                        "icon": "garage",
                        "link": reverse_lazy("admin:app_carro_changelist"),
                    },
                ],
            },
            {
                "title": "Tabelas",
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": "Vaga",
                        "icon": "place_item",
                        "link": reverse_lazy("admin:app_vaga_changelist"),
                    },
                    {
                        "title": "Tipo",
                        "icon": "list",
                        "link": reverse_lazy("admin:app_tipo_changelist"),
                    },
                ],
            },
        ],

    },
}