68-system/
│
├── config/
│   ├── __init__.py
│   ├── settings/
│   │   ├── base.py           # INSTALLED_APPS = apps.users, apps.streaming...
│   │   ├── development.py    # SQLite, DEBUG, local 68 LIVE ws://
│   │   ├── production.py     # Postgres, Redis, YT creds, ALLOWED_HOSTS
│   │   └── test.py
│   ├── urls.py               # /api/v1/ -> apps.*.urls
│   ├── wsgi.py
│   └── asgi.py               # for HERE websocket + 68 LIVE signaling
│
├── apps/
│   ├── users/
│   │   ├── models.py         # User(school_id, role: teacher/student)
│   │   ├── services.py       # create_user_school_id(), login_by_school_id
│   │   ├── selectors.py      # get_user_by_school_id()
│   │   ├── views.py          # APIView only calls services/selectors
│   │   ├── serializers.py
│   │   └── urls.py
│   │
│   ├── schools/
│   │   ├── models.py         # School, Subscription
│   │   ├── services.py
│   │   └── selectors.py
│   │
│   ├── streaming/            # Your own streaming - NOT Zoom
│   │   ├── models.py         # LiveSession(room_id, status=LIVE, viewers=42)
│   │   ├── services.py       # go_live_service(), stop_stream_service()
│   │   │                     # does NOT record, just creates room
│   │   ├── selectors.py      # get_active_session(school_id)
│   │   ├── consumers.py      # WebRTC signaling + 22 watching count (Redis)
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── recordings/           # Client-side recording + VOD
│   │   ├── models.py         # Recording(local_path, youtube_id, upload_status: 72%)
│   │   ├── services.py       # handle_chunk_upload(), mark_ready_to_publish()
│   │   ├── selectors.py      # get_past_classes_vod(school_id) -> YouTube-like grid
│   │   └── views.py          # /api/v1/recordings/upload-chunk/
│   │
│   ├── here_engagement/      # Your HERE core
│   │   ├── models.py         # HereEvent(session, timestamp=12:05, type=QUESTION, text)
│   │   ├── services.py       # ask_here_service(), log_engagement()
│   │   ├── selectors.py      # get_questions_for_session(), attendance_verified()
│   │   └── consumers.py      # Chat Replay WS
│   │
│   ├── chapters/
│   │   ├── services.py       # THIS IS KEY: build_chapters_from_here()
│   │   │                     # 00:00 Intro + 12:05 QUESTION What is derivative HERE
│   │   ├── selectors.py      # get_chapters_for_replay(video_id)
│   │   └── views.py
│   │
│   ├── youtube_integration/
│   │   ├── services.py       # publish_to_youtube(), update_description_with_chapters()
│   │   ├── selectors.py
│   │   └── models.py         # YoutubeCredential(teacher)
│   │
│   ├── classes/
│   │   ├── models.py         # ClassRoom(Systems 101, 28 students)
│   │   ├── services.py
│   │   └── selectors.py
│   │
│   ├── calendar/
│   │   ├── models.py         # CalendarEvent(Oct 25 Systems Dynamics Lab)
│   │   └── services.py
│   │
│   └── analytics/
│       ├── selectors.py      # get_here_stats(): 42 active, 87% engagement
│       └── services.py       # export_attendance_csv_for_moodle()
│
├── common/
│   ├── exceptions.py         # BusinessError, UploadError
│   ├── permissions.py        # IsTeacher, IsStudent, IsSameSchool
│   ├── pagination.py         # YouTube-like pagination
│   └── mixins.py
│
├── infrastructure/
│   ├── storage/              # youtube_client.py, local_file_storage.py
│   ├── webrtc/               # livekit or janus wrapper for own SFU
│   └── email/
│
├── requirements/
│   ├── base.txt              # django, drf, channels, google-api-python-client, redis
│   ├── development.txt
│   └── production.txt        # gunicorn, psycopg2
│
├── templates/
├── static/
├── media/                    # only dev, prod is YouTube
├── docker-compose.yml        # web, db postgres, redis, nginx
├── Dockerfile
├── Makefile
└── manage.py