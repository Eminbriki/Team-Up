document.getElementById("userForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = new URLSearchParams();
    data.append("first_name", document.getElementById("first_name").value);
    data.append("last_name", document.getElementById("last_name").value);
    data.append("matriculation_number", document.getElementById("matriculation_number").value);
    data.append("email", document.getElementById("email").value);
    data.append("study_program", document.getElementById("study_program").value);

    const res = await fetch("/api/create_user", {
        method: "POST",
        body: data,
        headers: { "Content-Type": "application/x-www-form-urlencoded" }
    });

    const json = await res.json();
    alert("User created!");

    // ⭐ Store user ID locally
    localStorage.setItem("user_id", json.user_id);
});
