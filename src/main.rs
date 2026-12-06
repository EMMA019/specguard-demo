mod http;

fn main() {
    let client = http::Client::new("https://example.com");
    println!("client ready for {}", client.base_url());
}
