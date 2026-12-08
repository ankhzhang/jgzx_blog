"""项目公开可见性（普通用户 B 在公开列表/详情/评论区的可见规则）。

1. 未过截止时间 → B 一定能看见（与「结束后可见」开关无关）
2. 过了截止时间（哪怕还是「已发布」）+ 开关关 → B 看不见
3. 已招满/已结束 + 开关开 → B 能看见
4. 已招满/已结束 + 开关关 → B 看不见

发布者本人、管理员不受此限制。
"""
from django.db.models import F, Q
from django.utils import timezone


def public_project_visibility_q(*, now=None):
    """普通用户在公开列表中可见项目的 Q 条件。"""
    now = now or timezone.now()
    return (
        # 招募中：已发布且未过截止时间
        Q(status='published', deadline__gt=now)
        | (
            # 已结束（过截止时间或状态为已招满/已结束）且允许对外可见
            Q(status__in=['published', 'recruit_full', 'ended'])
            & (Q(status__in=['recruit_full', 'ended']) | Q(deadline__lte=now))
            & Q(is_visible_when_ended=True)
        )
    )


def end_expired_projects(queryset, *, now):
    return queryset.filter(
        status__in=('published', 'recruit_full'), deadline__lte=now
    ).update(status='ended', version=F('version') + 1, updated_at=now)


def refresh_expired_project(project, *, now):
    if project.status in ('published', 'recruit_full') and project.deadline <= now:
        end_expired_projects(type(project).objects.filter(pk=project.pk), now=now)
        project.refresh_from_db()


def is_project_publicly_visible(project, *, now=None) -> bool:
    refresh_expired_project(project, now=now or timezone.now())
    if project.status not in ('published', 'recruit_full', 'ended'):
        return False
    return project.status == 'published' or project.is_visible_when_ended
