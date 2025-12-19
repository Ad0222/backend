# from sqladmin import ModelView
# from .models import Project, Client

# class ProjectAdmin(ModelView, model=Project):
#     column_list = [
#         Project.id,
#         Project.name,
#         Project.description,
#         Project.image,
#     ]

#     form_columns = [
#         Project.name,
#         Project.description,
#         Project.image,
#     ]


# class ClientAdmin(ModelView, model=Client):
#     column_list = [
#         Client.id,
#         Client.name,
#         Client.designation,
#         Client.description,
#         Client.image,
#     ]

#     form_columns = [
#         Client.name,
#         Client.designation,
#         Client.description,
#         Client.image,
#     ]
from sqladmin import ModelView
from fastapi import UploadFile
import os
from .models import Project, Client

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


def clean_filename(filename: str) -> str:
    return filename.replace(" ", "_")


class ProjectAdmin(ModelView, model=Project):
    column_list = [Project.id, Project.name, Project.description, Project.image]

    async def on_model_change(self, data, model, is_created):
        file = data.get("image")

        if isinstance(file, UploadFile):
            filename = clean_filename(file.filename)
            path = os.path.join(UPLOAD_DIR, filename)

            with open(path, "wb") as f:
                f.write(await file.read())

            model.image = path


class ClientAdmin(ModelView, model=Client):
    column_list = [
        Client.id,
        Client.name,
        Client.designation,
        Client.description,
        Client.image,
    ]

    async def on_model_change(self, data, model, is_created):
        file = data.get("image")

        if isinstance(file, UploadFile):
            filename = clean_filename(file.filename)
            path = os.path.join(UPLOAD_DIR, filename)

            with open(path, "wb") as f:
                f.write(await file.read())

            model.image = path
