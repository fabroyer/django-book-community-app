from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('critical', '0001_initial'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='userfollows',
            options={'verbose_name_plural': 'UserFollows'},
        ),
    ]
