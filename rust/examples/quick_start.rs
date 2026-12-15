use crawlora_mtggoldfish::{
    Client, ModelMtggoldfishAutocompleteResponseDoc, MtggoldfishAutocompleteParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .mtggoldfish
        .autocomplete(MtggoldfishAutocompleteParams {
            q: Some("Lightning Bolt".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelMtggoldfishAutocompleteResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
