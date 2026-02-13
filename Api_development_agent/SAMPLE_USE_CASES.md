# Sample Use Cases to Test API Development Agent

Use these prompts in Cursor Composer to test your Python API development agent.

## Basic CRUD APIs

### 1. Simple Todo API
```
Create a todo list API with the following endpoints:
- GET /todos - Get all todos
- POST /todos - Create a new todo
- GET /todos/{id} - Get a specific todo
- PUT /todos/{id} - Update a todo
- DELETE /todos/{id} - Delete a todo

Each todo should have: title, description, completed (boolean), created_at
```

### 2. User Management API
```
Build a user management API with:
- User registration (POST /users/register)
- User login (POST /users/login)
- Get all users (GET /users)
- Get user by ID (GET /users/{id})
- Update user (PUT /users/{id})
- Delete user (DELETE /users/{id})

User fields: name, email, password, age, created_at
```

### 3. Product Catalog API
```
Create a product catalog API with CRUD operations:
- List products (GET /products)
- Create product (POST /products)
- Get product (GET /products/{id})
- Update product (PUT /products/{id})
- Delete product (DELETE /products/{id})

Product fields: name, description, price, stock_quantity, category
```

## Intermediate APIs

### 4. Blog API with Relationships
```
Build a blog API with:
- Posts endpoints (CRUD)
- Comments endpoints (CRUD)
- Categories endpoints (CRUD)

A post can have multiple comments and belong to a category.
Post fields: title, content, author, category_id, created_at
Comment fields: content, post_id, author, created_at
Category fields: name, description
```

### 5. E-commerce API
```
Create an e-commerce API with:
- Products (name, price, description, stock)
- Orders (order_date, total_amount, status)
- Order Items (quantity, price, product_id, order_id)

Endpoints for products and orders with proper relationships.
```

### 6. Task Management API
```
Build a task management API with:
- Projects (name, description, start_date, end_date)
- Tasks (title, description, status, priority, project_id, assigned_to)
- Users (name, email, role)

Include endpoints to get tasks by project and tasks by user.
```

## Advanced APIs

### 7. Library Management System
```
Create a library management API with:
- Books (title, author, isbn, published_date, available_copies)
- Members (name, email, membership_date)
- Borrowing records (book_id, member_id, borrow_date, return_date, status)

Include endpoints to:
- Borrow a book
- Return a book
- Get all books borrowed by a member
- Get all members who borrowed a specific book
```

### 8. Restaurant Menu API
```
Build a restaurant menu API with:
- Categories (name, description)
- Menu Items (name, description, price, category_id, available)
- Orders (table_number, order_date, status, total_amount)
- Order Items (order_id, menu_item_id, quantity, price)

Include endpoints to filter menu items by category and availability.
```

### 9. Social Media API
```
Create a social media API with:
- Users (username, email, bio, created_at)
- Posts (content, user_id, created_at)
- Likes (user_id, post_id)
- Follows (follower_id, following_id)

Endpoints:
- Create post
- Like/unlike a post
- Follow/unfollow a user
- Get user's feed (posts from followed users)
- Get user's posts
```

## API with Authentication

### 10. Secure Notes API
```
Build a secure notes API with JWT authentication:
- User registration and login
- Protected endpoints for notes CRUD
- Each user can only access their own notes

Notes fields: title, content, user_id, created_at, updated_at
```

### 11. Expense Tracker API
```
Create an expense tracker API with authentication:
- User registration/login
- Categories (name, user_id)
- Expenses (amount, description, category_id, user_id, date)

Users can only see and manage their own expenses and categories.
```

## API with File Upload

### 12. File Storage API
```
Build a file storage API with:
- User authentication
- Upload file endpoint (POST /files/upload)
- List user's files (GET /files)
- Download file (GET /files/{id})
- Delete file (DELETE /files/{id})

File metadata: filename, file_size, file_type, uploaded_at, user_id
```

## API with Search & Filtering

### 13. Movie Database API
```
Create a movie database API with:
- Movies (title, director, release_year, genre, rating)
- Actors (name, birth_date, nationality)
- Movie-Actor relationships

Endpoints:
- CRUD for movies and actors
- Search movies by title
- Filter movies by genre or year
- Get movies by actor
- Get actors in a movie
```

### 14. Job Board API
```
Build a job board API with:
- Companies (name, industry, location)
- Jobs (title, description, salary_range, company_id, posted_date)
- Applications (job_id, applicant_name, applicant_email, resume_url, status)

Include search and filter endpoints for jobs by company, salary, or location.
```

## API with Pagination

### 15. News Articles API
```
Create a news articles API with:
- Articles (title, content, author, category, published_date, views)
- Categories (name, description)

Include pagination for listing articles and endpoints to:
- Get trending articles (most views)
- Get articles by category
- Get articles by date range
```

## Testing Checklist

After creating an API, test these scenarios:

- [ ] All CRUD endpoints work correctly
- [ ] Request validation works (invalid data returns 400)
- [ ] Error handling works (404 for not found, 500 for server errors)
- [ ] Tests are created and pass
- [ ] OpenAPI documentation is generated
- [ ] Folder structure is correct
- [ ] requirements.txt includes all dependencies
- [ ] README.md has setup instructions

## Quick Test Commands

Once an API is created, test it with:

```bash
# Install dependencies
cd api_project_name
pip install -r requirements.txt

# Run the API
uvicorn app.main:app --reload

# Run tests
pytest

# Check documentation
# Visit http://localhost:8000/docs
```

## Tips for Testing

1. Start with simple APIs (Todo, User) to verify basic functionality
2. Test with relationships (Blog, E-commerce) to check data modeling
3. Test authentication APIs to verify security
4. Test search/filter APIs to verify query handling
5. Check that each API creates its own folder
6. Verify all files are properly organized
7. Ensure tests are included and pass
