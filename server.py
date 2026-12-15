
from flask import Flask, render_template

app = Flask(__name__)

pokedex = [
    {
        'code': '0632',
        'name': 'Durant',
        'height': '1\' 00"',
        'weight': '72.8 lbs',
        'details': 'They lay their eggs deep inside their nests. When attacked by Heatmor, they retaliate using their massive mandibles.',
        'image_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/632.png'
    },

    {
        'code': '0800',
        'name': 'Necrozma',
        'height': '7\' 10"',
        'weight': '507.1 lbs',
        'details': 'It looks somehow pained as it rages around in search of light, which serves as its energy. It’s apparently from another world.',
        'image_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/800.png'
    },

    {
        'code': '0937',
        'name': 'Ceruledge',
        'height': '5\' 03"',
        'weight': '136.7 lbs',
        'details': 'The fiery blades on its arms burn fiercely with the lingering resentment of a sword wielder who fell before accomplishing their goal.',
        'image_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/937.png'
    }
]


@app.route('/')
def home():
    return render_template(
        'index.html',
        title='Pokedex Home Page',
        pokedex=pokedex
    )
@app.route('/pokemon/new')
def pokemon_new():
    return render_template(
        'new_pokemon.html',
        title='New Pokemon Page',
        pokedex=pokedex
    )

@app.route('/about')
def about():
    return render_template(
        'about.html',
        title='About Page',
        name='Thirawat keoya'
    )
