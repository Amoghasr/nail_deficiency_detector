from icrawler.builtin import GoogleImageCrawler

def scrape_images(keyword, num_images, save_dir):
    crawler = GoogleImageCrawler(storage={'root_dir': save_dir})
    crawler.crawl(keyword=keyword, max_num=num_images)

if __name__ == "__main__":
    categories = {
        "vitamin_d_deficiency": "nails vitamin d deficiency",
        "vitamin_b12_deficiency": "nails vitamin B12 deficiency",
        "iron_deficiency": "nails iron deficiency",
        "healthy_nails": "healthy human nails"
    }

    for folder, query in categories.items():
        print(f"Scraping: {query} → folder: {folder}")
        scrape_images(query, num_images=50, save_dir=f"nail_dataset/{folder}")