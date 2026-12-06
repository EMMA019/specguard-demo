pub struct Client {
    base_url: String,
}

impl Client {
    pub fn new(base_url: &str) -> Self {
        Client { base_url: base_url.to_string() }
    }

    pub fn base_url(&self) -> &str {
        &self.base_url
    }

    pub fn get(&self, path: &str) -> Result<String, String> {
        // Pretend HTTP call: the demo never touches the network.
        let _ = format!("{}/{}", self.base_url, path);
        Ok("200 OK".to_string())
    }
}
