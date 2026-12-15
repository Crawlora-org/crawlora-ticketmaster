use crawlora_ticketmaster::{
    Client, ModelTicketmasterEventsResponseDoc, TicketmasterSearchEventsParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .ticketmaster
        .search_events(TicketmasterSearchEventsParams {
            q: Some("basketball".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelTicketmasterEventsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
