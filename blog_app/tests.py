from django.test import TestCase

from blog_app.models import Post, User, Comment

# Create your tests here.
class UserTestCase(TestCase):

    def setUp(self):
        User.objects.create_user(
            username="Ivan", 
            email="jf@c.ru", 
            first_name="first_name"
            )
        
    def test_user_create(self):

        user = User.objects.get(username="Ivan")
        self.assertEqual(user.username, "Ivan")
    
    def test_user_delete(self):

        user = User.objects.get(username="Ivan")
        user.delete()

        self.assertFalse(User.objects.filter(username="Ivan").exists())

    def test_edit_user(self):

        user = User.objects.get(username="Ivan")
        user.username="Jack"
        user.save()
        new_name_user = User.objects.get(username="Jack")
        self.assertEqual(new_name_user.username, "Jack")


class PostTestCase(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="Ivan", 
            email="jf@c.ru", 
            first_name="first_name"
            )

        self.post = Post.objects.create(user=self.user, title="text_title_post", text="text_post"
        )


    def test_post_create(self):    
        self.assertEqual(self.post.title, "text_title_post")

    def test_post_edit(self):

        self.post.text = "new_text"
        self.post.save()

        new_text_post = Post.objects.get(user=self.user)
        self.assertEqual(new_text_post.text, "new_text")

    def test_post_delete(self):
        
        self.post.delete()
        
        self.assertFalse(Post.objects.filter(user=self.user).exists())

    def test_post_str(self):

        self.assertEqual(str(self.post), "text_title_post")

    def test_post_created_at(self):

        self.assertIsNotNone(self.post.created_at)

    def test_post_related_name(self):

        self.assertEqual(self.user.posts.count(), 1)

    def test_post_delete_cascade_comments(self):

        Comment.objects.create(post=self.post, user=self.user, text="text_comment")

        self.post.delete()

        self.assertEqual(Comment.objects.count(), 0)


class CommentTestCase(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="Ivan", 
            email="jf@c.ru", 
            first_name="first_name"
            )

        self.post = Post.objects.create(user=self.user, title="text_title_post", text="text_post"
        )

        self.comment = Comment.objects.create(post=self.post, user=self.user, text="text_comment"
        )

    def test_comment_create(self):

        self.assertEqual(self.comment.post, self.post)
        self.assertEqual(self.comment.user, self.user)
        self.assertEqual(self.comment.text, "text_comment")

    def test_comment_edit(self):

        self.comment.text = "new_text_comment"
        self.comment.save()

        new_text_comment = Comment.objects.get(pk=self.comment.pk)
        self.assertEqual(new_text_comment.text, "new_text_comment")

    def test_comment_delete(self):

        self.comment.delete()

        self.assertFalse(Comment.objects.filter(post=self.post).exists())

    def test_comment_str(self):

        self.assertEqual(str(self.comment), "Ivan -> text_comment")



        