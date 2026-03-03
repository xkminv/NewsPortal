from django.contrib.auth.models import User

user1 = User.objects.create_user('author1')
user2 = User.objects.create_user('author2')

author1 = Author.objects.create(user=user1)
author2 = Author.objects.create(user=user2)

categories = [
    Category.objects.create(name="Кино"),
    Category.objects.create(name="Бизнес"),
    Category.objects.create(name="Образование"),
    Category.objects.create(name="Технологии")

post1 = Post.objects.create(
    author=author1,
    type='article',
    title='Результаты Рейтинга работодателей в IT 2025',
    text='Давайте вместе узнаем, как изменился рынок за 2025 год. Если коротко, то IT-рынок штормит: компании перестраиваются, команды меняются, а вместе с ними меняется восприятие IT-брендов работодателей. Если 2024 год запомнился рекордными бюджетами и притоком новых игроков, то сейчас волна схлынула: новых работодателей почти нет, а конкуренция обострилась и среди специалистов, и среди компаний.'
)

post2 = Post.objects.create(
    author=author2,
    type='article',
    title='Полный гайд по Django для начинающих',
    text='В этой статье мы подробно объясняем, как работать с django и делаем свой первый проект.'
)

post3 = Post.objects.create(
    author=author1,
    type='news',
    title='"Дюна: Часть третья" на финальном этапе производства',
    text='Дюна: Часть третья" на финальном этапе. Дени Вильнёв объявил, что сьемки завершены и фильм находится на стадии добавления спец эффектов и монтажа отснятых сцен. Выход новой части франшизы запланирован на 2026 год.'
)

post1.category_set.add(categories[1], categories[3])  # Бизнес + технологии
post2.category_set.add(categories[2], categories[3])  # Образование + технологии
post3.category_set.add(categories[0], categories[3])  # Кино

comments = []
comments.append(Comment.objects.create(post=post1, user=user1, text='Отличная статья!'))
comments.append(Comment.objects.create(post=post1, user=user2, text='Согласен полностью'))
comments.append(Comment.objects.create(post=post2, user=user1, text='Интересный анализ'))
comments.append(Comment.objects.create(post=post3, user=user2, text='Будущее образования'))
comments.append(Comment.objects.create(post=post3, user=user1, text='Технологии меняют всё'))


# Пост 1 (лучший) - 4 лайка
post1.like()
post1.like()
post2.like()
post3.like()

# Комментарии
comments[0].like()  # +1 к лучшему посту
comments[1].like()  # +1 к лучшему посту
comments[2].dislike()  # -1 к посту 2
comments[3].like()
comments[4].like()

print("Текущие рейтинги постов:")
print(f"  {post1.title}: {post1.rating}")
print(f"  {post2.title}: {post2.rating}")
print(f"  {post3.title}: {post3.rating}")

author1.update_rating()
author2.update_rating()

print(f"\nРейтинг author1: {author1.rating}")
print(f"Рейтинг author2: {author2.rating}")

best_author = Author.objects.order_by('-rating').first()
print(f"\nЛучший пользователь: {best_author.user.username} (рейтинг: {best_author.rating})")

print("\nЛучшая статья:\n")
best_post = Post.objects.order_by('-rating').first()
print(f"Дата добавления: {best_post.created_at.strftime('%Y-%m-%d %H:%M')}")
print(f"Автор: {best_post.author.user.username}")
print(f"Рейтинг: {best_post.rating}")
print(f"Заголовок: {best_post.title}")
print(f"Превью: {best_post.preview()}")

best_post_comments = best_post.comments.all().order_by('-created_at')
print("Комментарии:")
for comment in best_post_comments:
    print(f"  {comment.created_at.strftime('%Y-%m-%d %H:%M')} | "
          f"{comment.user.username} | рейтинг: {comment.rating} | "
          f"'{comment.text[:50]}...'")