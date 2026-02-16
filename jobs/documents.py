from django_elasticsearch_dsl import Document, Index, fields
from django_elasticsearch_dsl.registries import registry

from .models import JobPost


jobposts_index = Index("jobposts")
jobposts_index.settings(
    number_of_shards=1,
    number_of_replicas=0
)


@registry.register_document
class JobPostDocument(Document):
    # ---------- Owner (ForeignKey to User) ----------
    owner_id = fields.IntegerField()
    owner_username = fields.KeywordField()
    owner_first_name = fields.TextField()
    owner_last_name = fields.TextField()
    owner_email = fields.KeywordField()

    # ---------- Skills (ManyToMany) ----------
    skills = fields.KeywordField(multi=True)

    class Index:
        name = "jobposts"

    class Django:
        model = JobPost
        fields = [
            "title",
            "company_name",
            "description",
            "is_active",
            "created_at",
        ]

    def prepare_owner_id(self, instance):
        return instance.owner_id

    def prepare_owner_username(self, instance):
        return instance.owner.username

    def prepare_owner_first_name(self, instance):
        return instance.owner.first_name

    def prepare_owner_last_name(self, instance):
        return instance.owner.last_name

    def prepare_owner_email(self, instance):
        return instance.owner.email

    def prepare_skills(self, instance):
        return list(instance.skills.values_list("name", flat=True))
