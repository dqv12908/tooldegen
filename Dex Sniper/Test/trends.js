const googleTrends = require('google-trends-api');

async function getTrendingSearches() {
    try {
        // Get real-time trending searches
        const response = await googleTrends.realTimeTrends({
            geo: 'US', // You can change this to any country code
            hl: 'en-US' // Adding language parameter
        });

        // Check if response is valid
        if (!response || typeof response !== 'string') {
            throw new Error('Invalid response from Google Trends API');
        }

        let data;
        try {
            data = JSON.parse(response);
        } catch (parseError) {
            console.error('Failed to parse API response:', response.substring(0, 200) + '...');
            throw new Error('Invalid JSON response from API');
        }

        // Validate data structure
        if (!data.default?.trendingSearchesDays?.[0]?.trendingSearches) {
            throw new Error('Unexpected data structure from API');
        }

        // Extract the top 5 trending searches
        const trendingSearches = data.default.trendingSearchesDays[0].trendingSearches
            .slice(0, 5)
            .map((item, index) => ({
                rank: index + 1,
                keyword: item.title.query,
                traffic: item.formattedTraffic,
                articles: item.articles?.[0]?.title || 'No related article available'
            }));

        console.log('\nTop 5 Trending Searches in the Last 4 Hours:');
        console.log('----------------------------------------');
        trendingSearches.forEach(item => {
            console.log(`\n${item.rank}. ${item.keyword}`);
            console.log(`   Traffic: ${item.traffic}`);
            console.log(`   Related Article: ${item.articles}`);
        });

    } catch (error) {
        console.error('Error fetching trending searches:', error.message);
        if (error.response) {
            console.error('API Response:', error.response);
        }
    }
}

// Run the script
getTrendingSearches(); 