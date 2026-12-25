<?php
/**
 * Plugin Name:       AI Tool Match Chatbot – AI Assistant for Customer Support & Leads
 * Plugin URI:        https://aitoolmatch.nl/en/assistant/wordpress/
 * Description:       AI chatbot that answers visitors 24/7 using your own website content and the fixed answers you add. No API key, no training, no made-up prices. Leads go straight to your inbox.
 * Version:           1.0.3
 * Requires at least: 5.8
 * Requires PHP:      7.4
 * Author:            AI Tool Match
 * Author URI:        https://aitoolmatch.nl/en/assistant/
 * License:           GPLv2 or later
 * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain:       ai-tool-match-assistant
 * Domain Path:       /languages
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'ATMA_VERSION', '1.0.3' );
define( 'ATMA_OPTION', 'atma_settings' );
define( 'ATMA_SCRIPT', 'https://aitoolmatch.nl/assistent/w.js' );

/**
 * Read the stored settings with defaults.
 *
 * @return array
 */
function atma_get_settings() {
	$defaults = array(
		'assistant_id' => '',
		'open_on_load' => 0,
		'hide_mobile'  => 0,
	);
	$saved = get_option( ATMA_OPTION, array() );
	return wp_parse_args( is_array( $saved ) ? $saved : array(), $defaults );
}

/**
 * Only a 10-character hexadecimal assistant code is valid.
 *
 * @param string $id Raw input.
 * @return string Clean code or empty string.
 */
function atma_clean_id( $id ) {
	$id = strtolower( trim( (string) $id ) );
	// Accept a pasted embed snippet as well: take the data-id value from it.
	if ( preg_match( '/data-id=["\']?([a-f0-9]{10})/i', $id, $m ) ) {
		$id = strtolower( $m[1] );
	}
	return preg_match( '/^[a-f0-9]{10}$/', $id ) ? $id : '';
}

/* ------------------------------------------------------------------ */
/* Front end                                                           */
/* ------------------------------------------------------------------ */

add_action( 'wp_enqueue_scripts', 'atma_enqueue' );
function atma_enqueue() {
	$s  = atma_get_settings();
	$id = atma_clean_id( $s['assistant_id'] );
	if ( '' === $id || is_admin() ) {
		return;
	}
	if ( ! empty( $s['hide_mobile'] ) && wp_is_mobile() ) {
		return;
	}
	wp_enqueue_script( 'atma-widget', ATMA_SCRIPT, array(), ATMA_VERSION, array( 'in_footer' => true, 'strategy' => 'async' ) );
}

add_filter( 'script_loader_tag', 'atma_script_tag', 10, 2 );
function atma_script_tag( $tag, $handle ) {
	if ( 'atma-widget' !== $handle ) {
		return $tag;
	}
	$s     = atma_get_settings();
	$attrs = ' data-id="' . esc_attr( atma_clean_id( $s['assistant_id'] ) ) . '"';
	if ( ! empty( $s['open_on_load'] ) ) {
		$attrs .= ' data-open="1"';
	}
	if ( false === strpos( $tag, ' async' ) ) {
		$attrs .= ' async';
	}
	return str_replace( ' src=', $attrs . ' src=', $tag );
}

/* ------------------------------------------------------------------ */
/* Settings page                                                       */
/* ------------------------------------------------------------------ */

add_action( 'admin_menu', 'atma_menu' );
function atma_menu() {
	add_options_page(
		__( 'AI Assistant', 'ai-tool-match-assistant' ),
		__( 'AI Assistant', 'ai-tool-match-assistant' ),
		'manage_options',
		'ai-tool-match-assistant',
		'atma_render_page'
	);
}

add_action( 'admin_init', 'atma_register' );
function atma_register() {
	register_setting(
		'atma',
		ATMA_OPTION,
		array(
			'type'              => 'array',
			'sanitize_callback' => 'atma_sanitize',
			'default'           => array(),
		)
	);
}

function atma_sanitize( $input ) {
	$input = is_array( $input ) ? $input : array();
	$raw   = isset( $input['assistant_id'] ) ? wp_unslash( $input['assistant_id'] ) : '';
	$id    = atma_clean_id( $raw );
	if ( '' !== trim( (string) $raw ) && '' === $id ) {
		add_settings_error( ATMA_OPTION, 'atma_bad_id', __( 'That assistant code is not valid. It is 10 characters, letters a-f and numbers, for example 3f9a1c07be.', 'ai-tool-match-assistant' ) );
	}
	return array(
		'assistant_id' => $id,
		'open_on_load' => empty( $input['open_on_load'] ) ? 0 : 1,
		'hide_mobile'  => empty( $input['hide_mobile'] ) ? 0 : 1,
	);
}

add_filter( 'plugin_action_links_' . plugin_basename( __FILE__ ), 'atma_action_links' );
function atma_action_links( $links ) {
	array_unshift( $links, '<a href="' . esc_url( admin_url( 'options-general.php?page=ai-tool-match-assistant' ) ) . '">' . esc_html__( 'Settings', 'ai-tool-match-assistant' ) . '</a>' );
	return $links;
}

function atma_is_dutch() {
	return 0 === strpos( determine_locale(), 'nl' );
}

function atma_render_page() {
	if ( ! current_user_can( 'manage_options' ) ) {
		return;
	}
	$s       = atma_get_settings();
	$site    = home_url( '/' );
	$base    = atma_is_dutch() ? 'https://aitoolmatch.nl/assistent/' : 'https://aitoolmatch.nl/en/assistant/';
	$create  = add_query_arg(
		array(
			'url'          => $site,
			'utm_source'   => 'wordpress',
			'utm_medium'   => 'plugin',
			'utm_campaign' => 'settings',
		),
		$base
	);
	$portal  = atma_is_dutch() ? 'https://aitoolmatch.nl/assistent/portaal/' : 'https://aitoolmatch.nl/en/assistant/portal/';
	?>
	<div class="wrap">
		<h1><?php esc_html_e( 'AI Assistant', 'ai-tool-match-assistant' ); ?></h1>
		<?php settings_errors( ATMA_OPTION ); ?>

		<?php if ( '' === $s['assistant_id'] ) : ?>
		<div class="card" style="max-width:720px">
			<h2><?php esc_html_e( 'Step 1: create your assistant (1 minute)', 'ai-tool-match-assistant' ); ?></h2>
			<p><?php esc_html_e( 'Your assistant is built from the public pages of this website. Try it first, then choose a plan. You get a 10-character assistant code.', 'ai-tool-match-assistant' ); ?></p>
			<p><a class="button button-primary" href="<?php echo esc_url( $create ); ?>" target="_blank" rel="noopener"><?php esc_html_e( 'Create my assistant', 'ai-tool-match-assistant' ); ?></a></p>
		</div>
		<?php endif; ?>

		<form method="post" action="options.php">
			<?php settings_fields( 'atma' ); ?>
			<table class="form-table" role="presentation">
				<tr>
					<th scope="row"><label for="atma_id"><?php esc_html_e( 'Assistant code', 'ai-tool-match-assistant' ); ?></label></th>
					<td>
						<input name="<?php echo esc_attr( ATMA_OPTION ); ?>[assistant_id]" id="atma_id" type="text" class="regular-text code" value="<?php echo esc_attr( $s['assistant_id'] ); ?>" placeholder="3f9a1c07be" autocomplete="off">
						<p class="description"><?php esc_html_e( 'Paste your assistant code or the full embed line from your portal. The plugin takes the code from it.', 'ai-tool-match-assistant' ); ?></p>
					</td>
				</tr>
				<tr>
					<th scope="row"><?php esc_html_e( 'Options', 'ai-tool-match-assistant' ); ?></th>
					<td>
						<label><input type="checkbox" name="<?php echo esc_attr( ATMA_OPTION ); ?>[open_on_load]" value="1" <?php checked( 1, (int) $s['open_on_load'] ); ?>> <?php esc_html_e( 'Open the chat window automatically', 'ai-tool-match-assistant' ); ?></label><br>
						<label><input type="checkbox" name="<?php echo esc_attr( ATMA_OPTION ); ?>[hide_mobile]" value="1" <?php checked( 1, (int) $s['hide_mobile'] ); ?>> <?php esc_html_e( 'Hide on mobile devices', 'ai-tool-match-assistant' ); ?></label>
					</td>
				</tr>
			</table>
			<?php submit_button(); ?>
		</form>

		<?php if ( '' !== $s['assistant_id'] ) : ?>
		<p><?php esc_html_e( 'The assistant is active on every page of your site. Open your site in a private window to see it.', 'ai-tool-match-assistant' ); ?></p>
		<?php endif; ?>
		<p>
			<a href="<?php echo esc_url( $portal ); ?>" target="_blank" rel="noopener"><?php esc_html_e( 'Open your portal (conversations, leads, fixed answers)', 'ai-tool-match-assistant' ); ?></a>
		</p>
	</div>
	<?php
}

/* Remove settings when the plugin is deleted. */
register_uninstall_hook( __FILE__, 'atma_uninstall' );
function atma_uninstall() {
	delete_option( ATMA_OPTION );
}
