from django_elasticsearch_dsl import Document, Index, fields
from django_elasticsearch_dsl.registries import registry

from .models import Profile


profiles_index = Index("profiles")
profiles_index.settings(
    number_of_shards=1,
    number_of_replicas=0
)


@registry.register_document
class ProfileDocument(Document):
    # ---------- User (OneToOne/ForeignKey) ----------
    user_id = fields.IntegerField()
    username = fields.KeywordField()
    first_name = fields.TextField()
    last_name = fields.TextField()
    email = fields.KeywordField()

    # ---------- Skills (ManyToMany) ----------
    skills = fields.KeywordField(multi=True)

    # ---------- Experiences (OneToMany via ForeignKey) ----------
    experiences = fields.NestedField(properties={
        "title": fields.TextField(),
        "company": fields.TextField(),
        "description": fields.TextField(),
        "start_date": fields.DateField(),
        "end_date": fields.DateField(),
    })

    class Index:
        name = "profiles"

    class Django:
        model = Profile
        fields = [
            "headline",
            "summary",
            "location",
        ]

    def prepare_user_id(self, instance):
        return instance.user_id

    def prepare_username(self, instance):
        return instance.user.username

    def prepare_first_name(self, instance):
        return instance.user.first_name

    def prepare_last_name(self, instance):
        return instance.user.last_name

    def prepare_email(self, instance):
        return instance.user.email

    def prepare_skills(self, instance):
        return list(instance.skills.values_list("name", flat=True))

    def prepare_experiences(self, instance):
        qs = instance.experiences.all()
        return [
            {
                "title": e.title,
                "company": e.company,
                "description": e.description,
                "start_date": e.start_date,
                "end_date": e.end_date,
            }
            for e in qs
        ]
