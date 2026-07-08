function checkForm(){
    const user=document.getElementById("username").value;
    const pass=document.getElementById("password").value;

    if(user==="" || pass===""){
        document.getElementById("error").innerText="すべて入力してください。";
        return false;
    }

    return true;
}