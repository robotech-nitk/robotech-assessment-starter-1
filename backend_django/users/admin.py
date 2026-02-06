from django.contrib import admin
from .models import User, MemberProfile, Sig, TeamPosition, Role, AuditLog, ProfileFieldDefinition

admin.site.register(User)
admin.site.register(MemberProfile)
admin.site.register(Sig)
admin.site.register(TeamPosition)
admin.site.register(Role)
admin.site.register(AuditLog)
admin.site.register(ProfileFieldDefinition)
    