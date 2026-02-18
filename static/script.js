const API_URL = "http://127.0.0.1:5000/api/posts";

// Function to fetch posts from Backend
async function loadPosts() {
    const response = await fetch(API_URL);
    const posts = await response.json();
    
    const feed = document.getElementById('feed');
    feed.innerHTML = ''; // Clear current feed

    posts.forEach(post => {
        const postDiv = document.createElement('div');
        postDiv.className = 'post-card';
        postDiv.innerHTML = `
            <div class="post-author">${post.author}</div>
            <div class="post-content">${post.content}</div>
            <div class="post-time">${new Date(post.created_at).toLocaleString()}</div>
        `;
        feed.appendChild(postDiv);
    });
}

// Function to submit a new post
async function submitPost() {
    const author = document.getElementById('authorInput').value;
    const content = document.getElementById('contentInput').value;

    if(!author || !content) return alert("Please fill in all fields");

    await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ author: author, content: content })
    });

    // Clear inputs and reload feed
    document.getElementById('contentInput').value = '';
    loadPosts(); 
}

// Load posts when page opens
loadPosts();