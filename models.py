from django.db import models
from django.contrib.auth.models import User

class Author(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    rating = models.IntegerField(default=0)
    
    def update_rating(self):
        post_ratings = self.post_set.aggregate(total=models.Sum('rating'))['total'] or 0
        post_rating_contrib = post_ratings * 3
        
        author_comments = Comment.objects.filter(user=self.user)
        author_comments_rating = author_comments.aggregate(total=models.Sum('rating'))['total'] or 0
        
        post_comments = Comment.objects.filter(post__author=self)
        post_comments_rating = post_comments.aggregate(total=models.Sum('rating'))['total'] or 0
        
        self.rating = post_rating_contrib + author_comments_rating + post_comments_rating
        self.save()
    
    def __str__(self):
        return self.user.username

class Category(models.Model):
    name = models.CharField(max_length=255, unique=True)
    
    def __str__(self):
        return self.name

class Post(models.Model):
    TYPE_CHOICES = [
        ('article', 'статья'),
        ('news', 'новость'),
    ]
    
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    title = models.CharField(max_length=255)
    text = models.TextField()
    rating = models.IntegerField(default=0)
    
    def preview(self):
        preview_text = self.text[:124]
         
        if len(self.text) > 124
            preview_text += '...'
        return preview_text
    
    def like(self):
        self.rating += 1
        self.save()
        self.author.update_rating()
    
    def dislike(self):
        self.rating -= 1
        self.save()
        self.author.update_rating()
    
    def __str__(self):
        return self.title

class PostCategory(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(default=0)
    
    def like(self):
        self.rating += 1
        self.save()
        self.post.author.update_rating()
    
    def dislike(self):
        self.rating -= 1
        self.save()
        self.post.author.update_rating()
    
    def __str__(self):
        return f"Комментарий пользователя {self.user.username} к {self.post.title}"